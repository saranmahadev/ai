An **autoencoder** learns to copy its input to its output through a narrow middle layer. To succeed it must find a compact description, with no labels at all.

**You need:** [[The Multilayer Feedforward Network]] and [[Dimensionality Reduction in Practice]].

![An input is squeezed by an encoder into a small code, then expanded by a decoder.](_figures/autoencoder.svg)

## Why the narrow middle matters

If the middle layer were as wide as the input, the network could pass values straight through and learn nothing. Forcing 64 numbers through 2 makes it keep what varies between examples and drop the rest.

## Against PCA

A linear autoencoder with squared error finds the same subspace as [[Principal Component Analysis|PCA]]. Non-linear layers can bend it.

```python
import numpy as np
from sklearn.datasets import load_digits
digits = load_digits()
X, y = digits.data / 16.0, digits.target
rng = np.random.default_rng(0)
order = rng.permutation(len(y))
tr, te = order[:1200], order[1200:]

class Net:
    """A small ReLU network trained with Adam. `linear` lists hidden layers that skip the ReLU."""
    def __init__(self, sizes, seed=0, linear=()):
        r = np.random.default_rng(seed)
        self.W = [r.normal(0, np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]
        self.B = [np.zeros(b) for b in sizes[1:]]
        self.linear, self.state, self.t = set(linear) | {len(self.W) - 1}, {}, 0

    def forward(self, x):
        self.hs = [x]
        for i, (W, B) in enumerate(zip(self.W, self.B)):
            z = self.hs[-1] @ W + B
            self.hs.append(z if i in self.linear else np.maximum(z, 0))
        return self.hs[-1]

    def step(self, d, lr=0.003, frozen=0):               # d is the loss gradient at the output
        self.t += 1
        for i in range(len(self.W) - 1, -1, -1):
            grads = (self.hs[i].T @ d, d.sum(0))
            if i:
                d = d @ self.W[i].T
                if i - 1 not in self.linear:
                    d = d * (self.hs[i] > 0)
            if i < frozen:
                continue
            for j, (p, g) in enumerate(zip((self.W[i], self.B[i]), grads)):
                m, v = self.state.get((i, j), (0, 0))
                m, v = 0.9 * m + 0.1 * g, 0.999 * v + 0.001 * g * g
                self.state[i, j] = (m, v)
                p -= lr * (m / (1 - 0.9 ** self.t)) / (np.sqrt(v / (1 - 0.999 ** self.t)) + 1e-8)

def softmax(z):
    e = np.exp(z - z.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True)

def fit_classifier(net, x, t, steps, lr=0.003, frozen=0):
    for _ in range(steps):
        rows = rng.integers(0, len(t), 32)
        p = softmax(net.forward(x[rows]))
        p[np.arange(32), t[rows]] -= 1
        net.step(p / 32, lr, frozen)

from sklearn.decomposition import PCA

for k in (2, 8):
    net = Net([64, 64, k, 64, 64], linear=(1,))          # the code itself is linear
    for _ in range(4000):
        x = X[tr][rng.integers(0, 1200, 64)]
        net.step((net.forward(x) - x) / 32)
    pca = PCA(k).fit(X[tr])
    print(f"code size {k}:  autoencoder {np.mean((net.forward(X[te]) - X[te]) ** 2):.4f}"
          f"   PCA {np.mean((pca.inverse_transform(pca.transform(X[te])) - X[te]) ** 2):.4f}")
```

```output
code size 2:  autoencoder 0.0381   PCA 0.0532
code size 8:  autoencoder 0.0154   PCA 0.0244
```

At small code sizes the curved description reconstructs better.

## Reading the errors

With a code of 2 the autoencoder's error is 0.038 against PCA's 0.053, and with 8 it is 0.015 against 0.024. PCA can only use flat directions. The price is training time and settings to choose, where PCA has a direct solution.

## Variants

* **Denoising:** feed a corrupted input, ask for the clean one. It must learn what images look like, not just copy (Vincent and others, 2008).
* **Sparse:** many units, few active at once; used to take large models' activations apart.
* **[[Variational Autoencoders]]:** a code you can sample from to generate.

## Uses

Compression, denoising, spotting anomalies (unusual inputs reconstruct badly). Good reconstruction does not guarantee a code useful for other tasks: it spends capacity on whatever covers most pixels.

Source: Hinton and Salakhutdinov, [Reducing the dimensionality of data with neural networks](https://doi.org/10.1126/science.1127647) (2006).

## Practise

<details><summary>Why is a bottleneck needed?</summary>
Without it, or another constraint, the network can simply copy.
</details>

## Key terms

* **Code:** the compact representation in the middle.
