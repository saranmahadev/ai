A **restricted** Boltzmann machine has one layer of visible units and one of hidden units, with no links inside a layer. That makes sampling a whole layer possible in one step.

**You need:** [[Boltzmann Machines]].

![Visible units below and hidden units above; connections run only between the two layers.](_figures/rbm.svg)

## Two groups that only talk across

With no links inside a layer, nothing in the hidden layer depends on anything else there once the visible layer is known. So every hidden unit can be sampled at once, then every visible unit.

## Why the restriction helps

Given the visible layer, the hidden units are independent of each other, and the reverse:

$$P(h_j = 1 \mid v) = \sigma(b_j + \textstyle\sum_i w_{ij} v_i)$$

## Contrastive divergence

Instead of running the model to equilibrium, start at a data point, go **up, down, up** once, and use that reconstruction as the model's sample ([[Contrastive Divergence]]).

```python
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
digits = load_digits()
X, y = (digits.data > 7).astype(float), digits.target
rng = np.random.default_rng(0)
order = rng.permutation(1797)
tr, te = order[:1200], order[1200:]
sig = lambda z: 1 / (1 + np.exp(-z))

W, a, b = rng.normal(0, 0.01, (64, 64)), np.zeros(64), np.zeros(64)
for epoch in range(1, 61):
    for start in range(0, 1200, 20):
        v0 = X[tr[start:start + 20]]
        h0 = sig(v0 @ W + b)
        h = (rng.random(h0.shape) < h0).astype(float)      # sample the hidden layer
        v1 = sig(h @ W.T + a)                              # reconstruct
        h1 = sig(v1 @ W + b)
        W += 0.1 * (v0.T @ h0 - v1.T @ h1) / 20
        a += 0.1 * (v0 - v1).mean(0)
        b += 0.1 * (h0 - h1).mean(0)
    if epoch in (1, 10, 60):
        v = X[te]
        recon = sig(sig(v @ W + b) @ W.T + a)
        print(f"epoch {epoch:2}: reconstruction error {np.mean((recon - v) ** 2):.3f}")

clf = LogisticRegression(max_iter=5000).fit(sig(X[tr] @ W + b), y[tr])
print(f"classifier on the 64 hidden features: {clf.score(sig(X[te] @ W + b), y[te]):.3f}")
raw = LogisticRegression(max_iter=5000).fit(X[tr], y[tr])
print(f"classifier on the raw pixels:         {raw.score(X[te], y[te]):.3f}")
```

```output
epoch  1: reconstruction error 0.134
epoch 10: reconstruction error 0.057
epoch 60: reconstruction error 0.014
classifier on the 64 hidden features: 0.943
classifier on the raw pixels:         0.935
```

Learned without labels, the features serve about as well as the pixels, slightly better here: a modest gain on images this small. Reconstruction error is a handy progress signal, not the quantity being optimised.

## Place in history

Stacked RBMs started the 2006 deep learning revival ([[Deep Belief Networks]]), and RBMs were used in the Netflix Prize era for recommendations ([Salakhutdinov and others, 2007](https://doi.org/10.1145/1273496.1273596)). They are rarely used now.

## Practise

<details><summary>Why can a whole layer be sampled at once?</summary>
Its units do not interact given the other layer.
</details>

## Key terms

* **Restricted:** no connections within a layer.
