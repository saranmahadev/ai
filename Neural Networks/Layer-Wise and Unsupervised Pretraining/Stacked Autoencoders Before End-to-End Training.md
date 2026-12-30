The same layer-by-layer recipe works with **autoencoders**, which are simpler than RBMs: train each to reconstruct the layer below.

**You need:** [[Autoencoders]] and [[Deep Belief Networks]].

## Learn to copy, then keep the summary

An autoencoder forced through a narrower code must summarise its input. Keeping the summarising half, and summarising the summaries, gives a stack of increasingly compact descriptions, before any label is used.

## The recipe

1. Train an autoencoder on the inputs; keep its encoder.
2. Encode the data, and train a second autoencoder on the codes.
3. Repeat, stack the encoders, add a classifier and fine-tune everything.

[Bengio and others (2006)](https://papers.nips.cc/paper/2006/hash/5da713a690c067105aeb2fae32403405-Abstract.html) studied this; adding noise (denoising autoencoders, [Vincent and others, 2008](https://doi.org/10.1145/1390156.1390294)) improved it.

## Measure it, and the modern alternative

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

def autoencoder(data, hidden, steps=2000):
    n = data.shape[1]
    W, b, V, c = rng.normal(0, 1 / np.sqrt(n), (n, hidden)), np.zeros(hidden), rng.normal(0, 1 / np.sqrt(hidden), (hidden, n)), np.zeros(n)
    for _ in range(steps):
        x = data[rng.integers(0, len(data), 20)]
        noisy = x * (rng.random(x.shape) > 0.2)            # denoising: blank some inputs
        h = sig(noisy @ W + b)
        out = sig(h @ V + c)
        d_out = (out - x) / 20                             # cross-entropy gradient
        d_h = (d_out @ V.T) * h * (1 - h)
        V -= 0.5 * h.T @ d_out; c -= 0.5 * d_out.sum(0)
        W -= 0.5 * noisy.T @ d_h; b -= 0.5 * d_h.sum(0)
    return [W, b]

pretrained, data = [], X[tr]
for hidden in sizes[1:]:
    W, b = autoencoder(data, hidden)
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
 100 labels:  random start 0.16   pretrained 0.91
1200 labels:  random start 0.09   pretrained 0.98
```

Now the same data with today's defaults, no pretraining: ReLU layers, suitable initial weights, and Adam.

```python
from sklearn.neural_network import MLPClassifier
for n in (100, 1200):
    scores = []
    for seed in range(3):
        rows = np.random.default_rng(seed).choice(tr, n, replace=False)
        net = MLPClassifier((64, 64, 64, 64), random_state=seed, max_iter=400).fit(X[rows], y[rows])
        scores.append(net.score(X[te], y[te]))
    print(f"{n:4} labels, ReLU and Adam, random start: {np.mean(scores):.2f}")
```

```output
 100 labels, ReLU and Adam, random start: 0.86
1200 labels, ReLU and Adam, random start: 0.98
```

With all the labels, modern training needs no pretraining, which is why the layer-wise recipe left everyday use. With only 100 labels the pretrained network is still ahead, because it also learned from 1,100 unlabelled images. That advantage is what [[Self-Supervised Learning]] exploits today.

## Practise

<details><summary>Why is the encoder kept and the decoder thrown away?</summary>
The classifier needs the path from input to representation only.
</details>

## Key terms

* **Fine-tuning:** adjusting all pretrained weights together on the final task.
