A **normalizing flow** turns noise into data through a chain of **invertible** steps. Because each step can be undone and its volume change computed, the exact probability of any data point is available.

**You need:** [[Variational Autoencoders]], [[Jacobian]] and [[Changing Variables in a Density]].

## Why the determinant appears

If a step stretches a region to twice the volume, the same probability is spread over twice the space, so the density halves. The determinant measures that stretch.

## Change of variables

With z = f(x):

$$\ln p(x) = \ln p_z(f(x)) + \ln\left|\det\frac{\partial f}{\partial x}\right|$$

```bench
id: flow-density
title: Stretch a density
fallback: Change an invertible transformation and watch the density stretch and squeeze.
```

## Coupling layers

The difficulty is a cheap determinant. Keep one half of the variables, and scale and shift the other half by amounts computed from the kept half. The Jacobian is triangular, so the log-determinant is just the sum of the log-scales, and the inverse is immediate (NICE, [2014](https://arxiv.org/abs/1410.8516); RealNVP, [2016](https://arxiv.org/abs/1605.08803)).

## Train it

Every lesson in this chapter learns the same target, eight small blobs in a ring, so the methods can be compared. The shared code:

```python
import numpy as np
rng = np.random.default_rng(0)
centres = 2 * np.array([[np.cos(a), np.sin(a)] for a in np.arange(8) * np.pi / 4])

def ring(n):
    return centres[rng.integers(0, 8, n)] + rng.normal(0, 0.1, (n, 2))

def report(x):
    d = np.linalg.norm(x[:, None] - centres[None], axis=2)
    good = d.min(1) < 0.3
    modes = sum((d.argmin(1)[good] == k).sum() > len(x) * 0.02 for k in range(8))
    return f"samples on a blob {good.mean():.0%}, blobs covered {modes}/8"

class MLP:
    """A small ReLU network with hand-written gradients and Adam."""

    def __init__(self, *sizes):
        self.p = [x for a, b in zip(sizes, sizes[1:]) for x in (rng.normal(0, np.sqrt(2 / a), (a, b)), np.zeros(b))]
        self.m, self.v, self.t = [0 * x for x in self.p], [0 * x for x in self.p], 0

    def __call__(self, x):
        self.h, n = [x], len(self.p) // 2
        for i in range(n):
            z = self.h[-1] @ self.p[2 * i] + self.p[2 * i + 1]
            self.h.append(np.maximum(z, 0) if i < n - 1 else z)
        return self.h[-1]

    def back(self, d):
        """Return (gradients of the weights, gradient of the input) for output gradient d."""
        g = [None] * len(self.p)
        for i in range(len(self.p) // 2 - 1, -1, -1):
            g[2 * i], g[2 * i + 1] = self.h[i].T @ d, d.sum(0)
            d = d @ self.p[2 * i].T
            if i:
                d = d * (self.h[i] > 0)
        return g, d

    def adam(self, g, lr=1e-3, b1=0.9):
        self.t += 1
        for k, (p, gr) in enumerate(zip(self.p, g)):
            self.m[k] = b1 * self.m[k] + (1 - b1) * gr
            self.v[k] = 0.999 * self.v[k] + 0.001 * gr * gr
            p -= lr * (self.m[k] / (1 - b1 ** self.t)) / (np.sqrt(self.v[k] / (1 - 0.999 ** self.t)) + 1e-8)
```

```python
nets = [MLP(1, 64, 64, 2) for _ in range(8)]          # each layer moves one coordinate, driven by the other

def forward(x):
    cache, logdet = [], 0
    for i, net in enumerate(nets):
        a, b = i % 2, 1 - i % 2
        h = net(x[:, [a]])
        s, t = np.tanh(h[:, 0]), h[:, 1]
        y = x.copy()
        y[:, b] = x[:, b] * np.exp(s) + t
        cache.append((x, s, a, b))
        logdet, x = logdet + s, y
    return x, logdet, cache

def inverse(z):
    for i in range(len(nets) - 1, -1, -1):
        a, b = i % 2, 1 - i % 2
        h = nets[i](z[:, [a]])
        x = z.copy()
        x[:, b] = (z[:, b] - h[:, 1]) * np.exp(-np.tanh(h[:, 0]))
        z = x
    return z

for step in range(5000):
    x = ring(256)
    z, logdet, cache = forward(x)
    d, grads = z / len(x), []
    for i in range(len(nets) - 1, -1, -1):
        xin, s, a, b = cache[i]
        ds = d[:, b] * xin[:, b] * np.exp(s) - 1 / len(x)
        g, da = nets[i].back(np.c_[ds * (1 - s ** 2), d[:, b]])
        dn = d.copy()
        dn[:, b] = d[:, b] * np.exp(s)
        dn[:, a] = d[:, a] + da[:, 0]
        grads.append((nets[i], g))
        d = dn
    norm = np.sqrt(sum(np.sum(p ** 2) for _, g in grads for p in g))
    for net, g in grads:                                 # clipping keeps the flow stable
        net.adam([p * min(1, 1 / norm) for p in g], 2e-3 if step < 3500 else 4e-4)
    if step in (0, 1000, 4999):
        print(f"step {step:4}: negative log-likelihood {np.mean(np.sum(z ** 2, 1) / 2 - logdet) + np.log(2 * np.pi):.2f}")

x = ring(5)
print(f"inverse recovers the input, error {np.abs(inverse(forward(x)[0]) - x).max():.0e}")
print(report(inverse(rng.normal(size=(2000, 2)))))
```

```output
step    0: negative log-likelihood 7.79
step 1000: negative log-likelihood 2.55
step 4999: negative log-likelihood 1.02
inverse recovers the input, error 4e-15
samples on a blob 74%, blobs covered 8/8
```

Training maximises the exact likelihood, with no bound and no opponent.

## Reading the run

The negative log-likelihood falls from 7.79 to 1.02, and the inverse recovers inputs to within 4e-15, which is rounding only. Yet 26% of samples miss the blobs: a continuous invertible map from one round cloud must leave thin bridges between separate clusters.

## Character

Invertibility restricts the architecture, and the latent space has the same size as the data. A continuous flow cannot tear one blob into eight separate ones, so a few samples land in between. Flows were used for images ([Glow, 2018](https://arxiv.org/abs/1807.03039)) and audio; their ideas live on in [[Flow Matching]].

## Practise

<details><summary>Why alternate which half is changed?</summary>
Otherwise one variable is never transformed.
</details>

## Key terms

* **Coupling layer:** an invertible step that transforms half the variables using the other half.
