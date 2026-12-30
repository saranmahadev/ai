Many weights in a trained network can be set to zero with little loss, if you prune gently and retrain.

**You need:** [[The Multilayer Feedforward Network]] and [[Overfitting and Double Descent]].

## Why small weights first

A weight near zero changes its output little, so removing it is the smallest disturbance, though a small weight on a large input can still matter. Retraining lets the remaining weights take over the lost work.

## Magnitude pruning

Remove the weights with the smallest absolute value, keeping a **mask** so they stay removed, then continue training.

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

import copy

model = Net([64, 128, 64, 10])
fit_classifier(model, X[tr], y[tr], 3000)
accuracy = lambda m: np.mean(m.forward(X[te]).argmax(1) == y[te])

print(f"full model: {accuracy(model):.3f}")
for share in (0.5, 0.8, 0.9, 0.95):
    m = copy.deepcopy(model)
    cut = np.quantile(np.concatenate([np.abs(w).ravel() for w in m.W]), share)
    mask = [np.abs(w) > cut for w in m.W]
    m.W = [w * k for w, k in zip(m.W, mask)]
    before = accuracy(m)
    m.state, m.t = {}, 0
    for _ in range(1500):                                    # retrain the survivors
        rows = rng.integers(0, 1200, 32)
        p = softmax(m.forward(X[tr][rows]))
        p[np.arange(32), y[tr][rows]] -= 1
        m.step(p / 32, 0.001)
        m.W = [w * k for w, k in zip(m.W, mask)]
    print(f"{share:.0%} removed: straight after {before:.3f}   after retraining {accuracy(m):.3f}")
```

```output
full model: 0.990
50% removed: straight after 0.973   after retraining 0.983
80% removed: straight after 0.822   after retraining 0.977
90% removed: straight after 0.193   after retraining 0.968
95% removed: straight after 0.271   after retraining 0.946
```

Cutting alone collapses at high sparsity; retraining recovers most of it.

```bench
id: prune-weights
title: Prune the smallest weights
fallback: Set a pruning threshold and see which weights are removed.
```

## Reading the retraining column

At 90% removed, accuracy is 0.193 straight after the cut and 0.968 after retraining. Judging a pruning method before retraining would reject it wrongly. At 95% even retraining cannot fully recover.

## Structured or not

| | Removes | Effect on speed |
| --- | --- | --- |
| **unstructured** | single weights | little, without special sparse kernels |
| **structured** | whole neurons, channels, heads | real: the matrices get smaller |

A sparse matrix must also store where its non-zeros are, so 90% sparsity does not mean a file ten times smaller.

## The lottery ticket hypothesis

Some sparse subnetworks, reset to their original starting weights, can train to match the full network ([Frankle and Carbin, 2018](https://arxiv.org/abs/1803.03635)). Finding them at large scale is harder.

## Practise

<details><summary>Why retrain after pruning?</summary>
The remaining weights can adjust to take over the removed ones' work.
</details>

## Key terms

* **Sparsity:** the fraction of weights that are zero.
