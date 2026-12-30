Train one RBM on the data, then another on its hidden activities, and so on. The stack gives a deep network a **starting point** learned without labels.

**You need:** [[Contrastive Divergence]].

![Layers are trained one at a time, each on the output of the one below, and then the whole stack is fine-tuned.](_figures/greedy.svg)

## One layer at a time

Training all layers at once from random weights was failing. Training a single layer is easy. So build the network from the bottom, each new layer learning to describe what the one below produces.

## Greedy layer-wise pretraining

[Hinton, Osindero and Teh (2006)](https://doi.org/10.1162/neco.2006.18.7.1527) showed that this made deep networks trainable when training from random weights often failed. Strictly, a deep belief network is a generative model whose top two layers form an RBM; in practice the weights were often used to initialise an ordinary classifier.

## Measure the effect

A network with four sigmoid layers, with and without pretraining:

```python
import numpy as np
from sklearn.datasets import load_digits
digits = load_digits()
X, y = digits.data / 16.0, digits.target
rng = np.random.default_rng(0)
order = rng.permutation(1797)
tr, te = order[:1200], order[1200:]
sig = lambda z: 1 / (1 + np.exp(-z))

def random_layers(sizes, seed):
    r = np.random.default_rng(seed)
    return [[r.normal(0, 1 / np.sqrt(a), (a, b)), np.zeros(b)] for a, b in zip(sizes, sizes[1:])]

def fine_tune(layers, rows, steps=3000, lr=0.5):
    """Ordinary backpropagation through sigmoid layers, then a softmax output."""
    layers = [[W.copy(), b.copy()] for W, b in layers] + [[np.zeros((layers[-1][0].shape[1], 10)), np.zeros(10)]]
    r = np.random.default_rng(1)
    def forward(x):
        hs = [x]
        for W, b in layers[:-1]:
            hs.append(sig(hs[-1] @ W + b))
        return hs, hs[-1] @ layers[-1][0] + layers[-1][1]
    for _ in range(steps):
        i = rows[r.integers(0, len(rows), 20)]
        hs, z = forward(X[i])
        d = np.exp(z - z.max(1, keepdims=True))
        d /= d.sum(1, keepdims=True)
        d[np.arange(20), y[i]] -= 1
        d /= 20
        for k in range(len(layers) - 1, -1, -1):
            W, b = layers[k]
            gW, gb = hs[k].T @ d, d.sum(0)
            if k:
                d = (d @ W.T) * hs[k] * (1 - hs[k])
            W -= lr * gW
            b -= lr * gb
    return np.mean(forward(X[te])[1].argmax(1) == y[te])

sizes = [64, 64, 64, 64, 64]                              # four hidden sigmoid layers

def rbm(data, hidden, epochs=30):
    W, a, b = rng.normal(0, 0.01, (data.shape[1], hidden)), np.zeros(data.shape[1]), np.zeros(hidden)
    for _ in range(epochs):
        for start in range(0, len(data), 20):
            v0 = data[start:start + 20]
            h0 = sig(v0 @ W + b)
            v1 = sig((rng.random(h0.shape) < h0) @ W.T + a)
            h1 = sig(v1 @ W + b)
            W += 0.1 * (v0.T @ h0 - v1.T @ h1) / 20
            a += 0.1 * (v0 - v1).mean(0)
            b += 0.1 * (h0 - h1).mean(0)
    return [W, b]

pretrained, data = [], X[tr]
for hidden in sizes[1:]:
    W, b = rbm(data, hidden)
    pretrained.append([W, b])
    data = sig(data @ W + b)

for n in (100, 1200):
    plain, pre = [], []
    for seed in range(3):
        rows = np.random.default_rng(seed).choice(tr, n, replace=False)
        plain.append(fine_tune(random_layers(sizes, seed), rows))
        pre.append(fine_tune(pretrained, rows))
    print(f"{n:4} labels:  random start {np.mean(plain):.2f}   pretrained {np.mean(pre):.2f}")
```

```output
 100 labels:  random start 0.16   pretrained 0.90
1200 labels:  random start 0.09   pretrained 0.97
```

With these four **sigmoid** layers and these settings, the random start does not learn at all, while pretrained weights give backpropagation somewhere useful to begin. Pretraining here uses all 1,200 images, without their labels.

## Reading the two rows

With random starting weights the four sigmoid layers score about chance, 0.09 to 0.16, even with 1,200 labels: the gradient barely reaches the early layers. Pretrained, the same network reaches 0.90 with 100 labels. The architecture was never the obstacle; the starting point was.

## Why it faded

[[Weight Initialization|Better initialisation]], ReLU activations, normalisation, more data and faster hardware made training from scratch work. The idea of learning from unlabelled data first returned as [[Self-Supervised Learning]].

## Practise

<details><summary>What does "greedy" mean here?</summary>
Each layer is trained on its own and then left fixed while the next one is trained.
</details>

## Key terms

* **Pretraining:** setting weights using an earlier, often unlabelled, task.
