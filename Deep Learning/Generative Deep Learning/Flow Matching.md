**Flow matching** learns a velocity field that carries noise into data. Training is as simple as diffusion's, and the paths are straighter.

**You need:** [[Diffusion Sampling]] and [[Normalizing Flows]].

## Arrows towards the data

Picture every point of the space with an arrow. A sample starts as noise and follows the arrows for one unit of time. Training only ever shows straight lines between a noise point and a data point, and the network averages their directions.

## The recipe

Pair a noise point x₀ with a data point x₁, pick a time t, and take the point on the straight line between them. Ask the network for the direction of that line:

$$L = E\,\big\lVert v_\theta\big((1-t)x_0 + t x_1,\; t\big) - (x_1 - x_0)\big\rVert^2$$

Lines cross, so the network learns their **average** direction at each point. Following that field from noise reproduces the data distribution. To generate, integrate from t = 0 to 1.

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
def time_features(x, t):                               # t runs from 0 (noise) to 1 (data)
    f = np.array([1, 2, 4, 8]) * np.pi * t[:, None]
    return np.c_[x, t, np.sin(f), np.cos(f)]

v = MLP(11, 128, 128, 128, 2)
for step in range(8000):
    x1 = ring(128)                                     # data
    x0 = rng.normal(size=x1.shape)                     # noise
    t = rng.random(128)
    xt = (1 - t)[:, None] * x0 + t[:, None] * x1       # a point on the straight line between them
    out = v(time_features(xt, t))
    g, _ = v.back(2 * (out - (x1 - x0)) / 128)         # target: the line's velocity
    v.adam(g, 3e-3 if step < 6000 else 5e-4)

for steps in (1, 2, 5, 10, 50):
    x = rng.normal(size=(2000, 2))
    for i in range(steps):
        x = x + v(time_features(x, np.full(2000, i / steps))) / steps
    print(f"{steps:2} steps: {report(x)}")
```

```output
 1 steps: samples on a blob 0%, blobs covered 0/8
 2 steps: samples on a blob 5%, blobs covered 0/8
 5 steps: samples on a blob 78%, blobs covered 8/8
10 steps: samples on a blob 88%, blobs covered 8/8
50 steps: samples on a blob 95%, blobs covered 8/8
```

A handful of steps already works; one step does not, because the averaged paths are still curved.

## Why one step fails

At the start, a noise point has not yet "chosen" a blob, so the average direction points to the middle of all of them. One big step goes there and lands in the empty centre: 0% on a blob. As the point moves, the direction turns towards one blob, so five steps already give 78%.

## Relation to diffusion

With Gaussian noise, the two are closely related descriptions of one family. **Rectified flow** straightens paths further by retraining on pairs the model itself produced. Several recent image and video generators train this way.

Sources: Lipman and others, [Flow Matching](https://arxiv.org/abs/2210.02747) (2022); Liu and others, [rectified flow](https://arxiv.org/abs/2209.03003) (2022).

## Practise

<details><summary>Why do straighter paths need fewer steps?</summary>
Following a straight line needs no course correction.
</details>

## Key terms

* **Velocity field:** the direction and speed to move at each point and time.
