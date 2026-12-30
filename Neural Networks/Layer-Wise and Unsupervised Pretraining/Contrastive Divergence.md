Training an RBM needs the correlations the **model** would produce on its own, which takes long sampling. **Contrastive divergence** replaces that with a short walk starting at the data.

**You need:** [[Restricted Boltzmann Machines]].

## What the two samples do

The data sample says "make patterns like this more likely". The model sample says "make patterns like your own current fantasies less likely". Learning stops when the two look alike. CD takes the fantasy from just beside the data.

## The shortcut

| | Negative sample from |
| --- | --- |
| exact gradient | the model's full distribution |
| **CD-k** | k up–down steps starting at a data point |
| persistent CD | a chain that keeps running between updates |

CD-1 is not the true gradient of anything exact, but it points in a useful direction and is cheap ([Hinton, 2002](https://doi.org/10.1162/089976602760128018); [Tieleman, 2008](https://doi.org/10.1145/1390156.1390290) for the persistent version).

## Where the shortcut can fail

A short walk from the data never visits regions far from all data. If the model wrongly gives such regions high probability, CD does not notice. The persistent chain keeps wandering and has a chance to find them.

## Compare on a model small enough to solve

Six visible and four hidden units, so the true probabilities can be computed by enumeration:

```python
import numpy as np
from itertools import product
sig = lambda z: 1 / (1 + np.exp(-z))
V = np.array(list(product([0, 1], repeat=6)), float)
data = np.array([[1,1,1,0,0,0], [0,0,0,1,1,1], [1,1,0,0,0,0], [0,0,0,0,1,1]], float)

def model_probs(W, a, b):
    p = np.exp(V @ a + np.log1p(np.exp(V @ W + b)).sum(1))
    return p / p.sum()

def train(method, seed=0):
    rng = np.random.default_rng(seed)
    W, a, b = rng.normal(0, 0.1, (6, 4)), np.zeros(6), np.zeros(4)
    chain = data.copy()
    for step in range(3000):
        h0 = sig(data @ W + b)
        if method == "exact":
            p = model_probs(W, a, b)
            v1, weight = V, p
        else:
            v = chain if method == "persistent" else data
            for _ in range(10 if method == "CD-10" else 1):
                h = (rng.random((4, 4)) < sig(v @ W + b)) * 1.0
                v = (rng.random((4, 6)) < sig(h @ W.T + a)) * 1.0
            chain, v1, weight = v, v, np.full(4, 0.25)
        h1 = sig(v1 @ W + b)
        W += 0.1 * (data.T @ h0 / 4 - v1.T @ (h1 * weight[:, None]))
        a += 0.1 * (data.mean(0) - weight @ v1)
        b += 0.1 * (h0.mean(0) - weight @ h1)
    p = model_probs(W, a, b)
    index = (data @ [32, 16, 8, 4, 2, 1]).astype(int)
    return p[index].sum()

for method in ("exact", "CD-1", "CD-10", "persistent"):
    print(f"{method:10}: probability the model gives to the four data patterns {np.mean([train(method, s) for s in range(5)]):.2f}")
```

```output
exact     : probability the model gives to the four data patterns 0.99
CD-1      : probability the model gives to the four data patterns 0.98
CD-10     : probability the model gives to the four data patterns 0.99
persistent: probability the model gives to the four data patterns 1.00
```

An ideal model would put all its probability on the four patterns. Even one step comes very close to the exact gradient here, and the persistent chain does at least as well. The exact gradient is only possible at toy sizes.

## Practise

<details><summary>Why does starting the chain at the data help?</summary>
It begins where the model should put probability, so even a few steps reveal where the model disagrees.
</details>

## Key terms

* **Negative phase:** the part of the update computed from the model's own samples.
