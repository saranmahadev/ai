**Contrastive learning** pulls two views of the same example together and pushes other examples away. No labels are needed.

**You need:** [[Self-Supervised Learning]] and [[Embeddings and Similarity Search]].

## Why push apart

Pulling two views together is easy to satisfy by mapping everything to one point. The other examples in the denominator prevent that: the positive must be closer to the anchor than all of them.

## The loss

For an anchor with its positive among a batch of others, with cosine similarity s and temperature τ (**InfoNCE**):

$$L = -\ln\frac{e^{s(a,p)/\tau}}{\sum_{k} e^{s(a,k)/\tau}}$$

```bench
id: contrastive-lineup
title: Pull the pair together
fallback: Move embeddings and change the temperature and watch the contrastive loss.
```

## It works

Two views of a digit: different positions, brightness and noise. Train without labels, then give a linear classifier only 50.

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

def place(images, seed):
    """Put each 8×8 digit at a random position on a 12×12 canvas."""
    r = np.random.default_rng(seed)
    out = np.zeros((len(images), 12, 12))
    for canvas, image in zip(out, images):
        i, j = r.integers(0, 5, 2)
        canvas[i:i + 8, j:j + 8] = image.reshape(8, 8)
    return out.reshape(len(images), 144)

from sklearn.linear_model import LogisticRegression

def views(images):
    out = np.zeros((len(images), 12, 12))
    for canvas, image in zip(out, images):
        i, j = rng.integers(0, 5, 2)
        canvas[i:i + 8, j:j + 8] = image.reshape(8, 8) * rng.uniform(0.6, 1.0)
    return (out + rng.normal(0, 0.1, out.shape)).reshape(len(images), 144)

net, B, tau = Net([144, 256, 128, 32]), 128, 0.2
pair = (np.arange(2 * B) + B) % (2 * B)                  # where each view's partner sits
for _ in range(2000):
    rows = rng.choice(tr, B, replace=False)
    z = net.forward(np.concatenate([views(X[rows]), views(X[rows])]))
    norm = np.linalg.norm(z, axis=1, keepdims=True)
    u = z / norm
    S = u @ u.T / tau
    np.fill_diagonal(S, -1e9)
    G = softmax(S)
    G[np.arange(2 * B), pair] -= 1
    du = (G + G.T) @ u / (2 * B * tau)
    net.step((du - u * np.sum(du * u, axis=1, keepdims=True)) / norm, 0.002)

def features(a):
    net.forward(a)
    return net.hs[-2]                                    # the layer before the 32-d output

test_x = place(X[te], 5)
few = np.random.default_rng(0).choice(tr, 50, replace=False)
for name, f in (("raw pixels", lambda a: a), ("contrastive features", features)):
    clf = LogisticRegression(max_iter=3000).fit(f(place(X[few], 11)), y[few])
    print(f"{name:21} accuracy {clf.score(f(test_x), y[te]):.2f}")
```

```output
raw pixels            accuracy 0.24
contrastive features  accuracy 0.70
```

Learning that position and noise do not matter, without a single label, is worth a great deal.

## Reading the two accuracies

With only 50 labels, raw pixels give 0.24 and the learned features 0.70. The labels were the same. The difference is what was learned beforehand from unlabelled views: which changes to ignore.

## Ingredients that matter

* **Augmentations** define what is ignored ([SimCLR, 2020](https://arxiv.org/abs/2002.05709)).
* **Many negatives:** large batches or a stored queue ([MoCo, 2019](https://arxiv.org/abs/1911.05722)).
* **Temperature:** small values focus on the hardest negatives.

## Practise

<details><summary>What if colour jitter is an augmentation and the task is telling ripe from unripe fruit?</summary>
The features learn to ignore exactly what is needed.
</details>

## Key terms

* **Positive pair:** two views of the same example.
