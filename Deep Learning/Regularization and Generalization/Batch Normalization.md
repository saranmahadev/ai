**Batch normalisation** rescales each feature to mean 0 and variance 1 using the current batch, then applies a learned scale and shift. It makes deep networks far easier to train.

**You need:** [[Weight Initialization]] and [[Variance and Standard Deviation]].

![A table of examples by features: batch normalisation works down a column, layer normalisation along a row.](_figures/norm-axes.svg)

## The problem it eases

Each layer learns from whatever the layers below send it, and that keeps changing in scale as they learn. Resetting every feature to a standard scale gives each layer steadier input.

## The computation

$$\hat x = \frac{x - \mu_B}{\sqrt{\sigma_B^2 + \varepsilon}},\qquad y = \gamma\hat x + \beta$$

γ and β are learned, so the layer can restore any scale that is useful.

## What it buys

A deep network with badly scaled weights, with and without it:

```python
import numpy as np

def train(bn, scale, depth=8, steps=200, lr=0.1, seed=0):
    r = np.random.default_rng(seed)
    X = r.normal(size=(512, 10)); y = (np.sum(X[:, :3], axis=1) > 0).astype(float)[:, None]
    sizes = [10] + [32] * depth + [1]
    W = [r.normal(0, scale / np.sqrt(a), (a, b)) for a, b in zip(sizes, sizes[1:])]
    G = [np.ones(b) for b in sizes[1:-1]]; B = [np.zeros(b) for b in sizes[1:]]
    for _ in range(steps):
        rows = r.integers(0, 512, 64)
        h, caches = X[rows], []
        for i in range(depth):
            z = h @ W[i]
            if bn:
                mu, sd = z.mean(0), np.sqrt(z.var(0) + 1e-5)
                zn = (z - mu) / sd
                z = G[i] * zn
            else:
                zn = sd = None
            z = z + B[i]
            caches.append((h, zn, sd, z))
            h = np.maximum(z, 0)
        out = h @ W[-1] + B[-1]
        d = (1 / (1 + np.exp(-np.clip(out, -50, 50))) - y[rows]) / len(rows)
        dz = d @ W[-1].T
        W[-1] -= lr * h.T @ d; B[-1] -= lr * d.sum(0)
        for i in range(depth - 1, -1, -1):
            h_in, zn, sd, z = caches[i]
            dz = dz * (z > 0)
            B[i] -= lr * dz.sum(0)
            if bn:
                dn = dz * G[i]
                G[i] -= lr * (dz * zn).sum(0)
                dz = (dn - dn.mean(0) - zn * (dn * zn).mean(0)) / sd      # gradient through mean and variance
            gW = h_in.T @ dz
            if i:
                dz = dz @ W[i].T
            W[i] -= lr * gW
    h = X
    for i in range(depth):
        z = h @ W[i]
        if bn:
            z = G[i] * (z - z.mean(0)) / np.sqrt(z.var(0) + 1e-5)
        h = np.maximum(z + B[i], 0)
    return np.mean(((h @ W[-1] + B[-1]) > 0) == y)

for scale in (0.3, 1.4):
    print(f"weight scale {scale}:  plain {train(False, scale):.2f}   with batch norm {train(True, scale):.2f}")
```

```output
weight scale 0.3:  plain 0.51   with batch norm 0.97
weight scale 1.4:  plain 1.00   with batch norm 1.00
```

With sensible weights both learn. With weights that are too small, only the normalised network does: it is forgiving of a poor start.

## Training and testing differ

At test time one example may arrive alone, so the layer uses **running averages** collected during training. In PyTorch this is what `model.eval()` switches.

## Reading the two lines

With weights at 1.4 both networks reach 1.00. At 0.3 the plain one is stuck at 0.51, which is guessing between two classes, because the signal shrinks layer after layer. Normalisation restores the scale at each step and reaches 0.97.

## Weaknesses

* Small batches give noisy statistics.
* Examples in a batch influence each other.
* Running statistics can be wrong when the data shifts.

## Why does it work?

The original paper (Ioffe and Szegedy, [2015](https://arxiv.org/abs/1502.03167)) credited reduced "internal covariate shift". Later work found that its main effect is a smoother loss landscape ([Santurkar and others, 2018](https://arxiv.org/abs/1805.11604)).

## Practise

<details><summary>Why can a layer with γ and β represent no normalisation at all?</summary>
Setting γ to the batch's standard deviation and β to its mean undoes it.
</details>

## Key terms

* **Running statistics:** averages kept for use at test time.
