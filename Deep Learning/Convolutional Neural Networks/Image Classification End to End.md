Put the pieces together: convolution, activation, pooling and a classifier, trained on real images of handwritten digits (8×8 pixels, bundled with scikit-learn).

**You need:** [[CNN Architectures: From LeNet to ResNet]] and [[Padding, Stride and Pooling]].

## The data

```python
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

digits = load_digits()
Xtr, Xte, ytr, yte = train_test_split(digits.images / 16.0, digits.target, test_size=0.3, random_state=0)
print("training images:", Xtr.shape, " test images:", Xte.shape)
```

```output
training images: (1257, 8, 8)  test images: (540, 8, 8)
```

## The flow of one image

An 8 × 8 image passes through 16 filters, becomes 16 maps, keeps the positive responses, is pooled to half size and is read by a linear layer with 10 outputs, one per digit.

## A CNN by hand

16 filters of 3×3, ReLU, 2×2 max pooling, then a linear layer onto 10 classes.

```python
def forward(W, X):
    windows = sliding_window_view(np.pad(X, ((0, 0), (1, 1), (1, 1))), (3, 3), axis=(1, 2))
    z = np.einsum("nhwij,kij->nkhw", windows, W[0]) + W[1][:, None, None]
    a = np.maximum(z, 0)
    n, k = a.shape[:2]
    blocks = a.reshape(n, k, 4, 2, 4, 2).transpose(0, 1, 2, 4, 3, 5).reshape(n, k, 4, 4, 4)
    pooled = blocks.max(axis=4)
    flat = pooled.reshape(n, -1)
    return flat @ W[2] + W[3], (windows, z, blocks, pooled, flat)

def train(seed=0, epochs=15, lr=0.2):
    r = np.random.default_rng(seed)
    W = [r.normal(0, 0.3, (16, 3, 3)), np.zeros(16), r.normal(0, 0.05, (256, 10)), np.zeros(10)]
    for _ in range(epochs):
        for rows in np.array_split(r.permutation(len(ytr)), len(ytr) // 32):
            scores, (windows, z, blocks, pooled, flat) = forward(W, Xtr[rows])
            P = np.exp(scores - scores.max(1, keepdims=True)); P /= P.sum(1, keepdims=True)
            d = (P - np.eye(10)[ytr[rows]]) / len(rows)
            dflat = d @ W[2].T
            gW2, gb2 = flat.T @ d, d.sum(0)
            n = len(rows)
            winners = blocks == pooled[..., None]                       # the pixel each max came from
            dblocks = dflat.reshape(n, 16, 4, 4, 1) * winners
            dz = dblocks.reshape(n, 16, 4, 4, 2, 2).transpose(0, 1, 2, 4, 3, 5).reshape(n, 16, 8, 8) * (z > 0)
            gW0 = np.einsum("nkhw,nhwij->kij", dz, windows)
            gb0 = dz.sum((0, 2, 3))
            for i, g in enumerate((gW0, gb0, gW2, gb2)):
                W[i] -= lr * g
    return W

W = train()
accuracy = lambda X, y: np.mean(forward(W, X)[0].argmax(1) == y)
print(f"train {accuracy(Xtr, ytr):.3f}   test {accuracy(Xte, yte):.3f}")
print("parameters:", sum(w.size for w in W))
```

```output
train 0.989   test 0.969
parameters: 2730
```

## Look at the mistakes

```python
pred = forward(W, Xte)[0].argmax(1)
wrong = np.flatnonzero(pred != yte)
print(len(wrong), "errors; first few (truth → guess):", [(int(yte[i]), int(pred[i])) for i in wrong[:5]])
```

```output
17 errors; first few (truth → guess): [(3, 5), (7, 4), (8, 4), (7, 4), (6, 1)]
```

## The same in PyTorch

```python no-run
import torch
from torch import nn
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

torch.manual_seed(0)
d = load_digits()
X = torch.tensor(d.images / 16.0, dtype=torch.float32).unsqueeze(1)      # (N, channels, height, width)
y = torch.tensor(d.target)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=0)

model = nn.Sequential(
    nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Flatten(), nn.Linear(32 * 2 * 2, 10))
optimiser = torch.optim.AdamW(model.parameters(), lr=0.01)

for epoch in range(20):
    for rows in torch.randperm(len(ytr)).split(32):
        loss = nn.functional.cross_entropy(model(Xtr[rows]), ytr[rows])
        optimiser.zero_grad(); loss.backward(); optimiser.step()

model.eval()
with torch.no_grad():
    print(f"test accuracy {(model(Xte).argmax(1) == yte).float().mean():.3f}")
```

```text
test accuracy 0.978
```

## Reading the results

Train 0.989 and test 0.969: a small gap, so little overfitting. There are 2,730 parameters, far fewer than a dense network of similar accuracy needs. Looking at the 17 errors is the useful step: (7, 4) appears twice in the first five, which suggests checking those images to see whether the digits are ambiguous at this resolution.

## Beyond digits

For real photographs one rarely trains from scratch: start from a pretrained network and adapt it ([[Transfer Learning and Fine-Tuning]]).

## Practise

<details><summary>Why does max pooling need to remember which pixel won?</summary>
The gradient flows back only to that pixel.
</details>

## Key terms

* **Classification head:** the final layers mapping features to classes.
