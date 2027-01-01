Given a noisy point, the network is asked one question: **what noise was added?** Answering it well turns out to mean knowing which way the data lies.

**You need:** [[Adding Noise Step by Step]] and [[Loss Functions for Deep Networks]].

## The training loop in words

1. Take a data point x₀.
2. Pick a time t at random and draw some noise ε.
3. Mix them into the noisy point xₜ with the one-line jump.
4. Show the network xₜ and t, and ask for ε.
5. Measure the squared error, and adjust.

$$L = E_{x_0,t,\varepsilon}\,\big\lVert \varepsilon - \varepsilon_\theta(x_t, t)\big\rVert^2$$

We made the noise ourselves, so we always know the right answer. No labels, no opponent, and no restriction on the network's shape.

## Train one

The data is eight small blobs arranged in a ring, which every lesson in this chapter uses so that the methods can be compared. Most of this block is a small network written out by hand; skim it.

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

The network gets the time along with the point, so a single network can serve every noise level.

```python
T = 100
beta = np.linspace(1e-4, 0.1, T)
alpha_bar = np.cumprod(1 - beta)

def features(x, t):
    """The noisy point and the time, encoded with a few waves."""
    f = np.array([1, 2, 4, 8]) * np.pi * t[:, None] / T
    return np.c_[x, t / T, np.sin(f), np.cos(f)]
```

```python
net = MLP(11, 128, 128, 128, 2)
for step in range(8000):
    x0 = ring(128)
    t = rng.integers(0, T, 128)
    eps = rng.normal(size=x0.shape)
    xt = np.sqrt(alpha_bar[t])[:, None] * x0 + np.sqrt(1 - alpha_bar[t])[:, None] * eps
    out = net(features(xt, t))
    g, _ = net.back(2 * (out - eps) / len(x0))
    net.adam(g, 3e-3 if step < 6000 else 5e-4)
    if step in (0, 2000, 7999):
        print(f"step {step:4}: noise prediction error {np.mean((out - eps) ** 2):.2f}")
```

```output
step    0: noise prediction error 1.86
step 2000: noise prediction error 0.41
step 7999: noise prediction error 0.26
```

The error falls from 1.86 to 0.26 and will not reach zero however long you train. The next section shows why.

## One point, followed

```python
x0 = np.array([2.0, 0.0])                    # a clean point, on one of the blobs
eps = np.array([-0.5, 1.0])                   # the noise we draw, and will ask the network to find
t = 50
keep, add = np.sqrt(alpha_bar[t]), np.sqrt(1 - alpha_bar[t])
xt = keep * x0 + add * eps
print(f"signal weight {keep:.2f}, noise weight {add:.2f}")
print("noisy point      ", np.round(xt, 2))
guess = net(features(xt[None], np.array([t])))[0]
print("network's noise  ", np.round(guess, 2), "  true noise", eps)
print("implied clean one", np.round((xt - add * guess) / keep, 2), "  true clean", x0)
```

```output
signal weight 0.52, noise weight 0.86
noisy point       [0.61 0.86]
network's noise   [0.28 0.43]   true noise [-0.5  1. ]
implied clean one [0.7  0.95]   true clean [2. 0.]
```

The network's answer is well off, and it is not a bad answer. We happened to draw noise that pushed the point away from its own blob at (2, 0) and towards another blob near (1.4, 1.4). Seen from (0.61, 0.86), coming from that second blob is the more plausible story.

Many clean points could have led to this noisy one. The network cannot know which did, so the best it can do is the **average** of the possible noises, weighted by how likely each is. That is what squared error rewards.

The last line also shows a step used later: once you have a guess of the noise, rearranging the jump formula gives a guess of the clean point.

## Why this is enough to generate

The average noise points **away** from where the data is dense. So its opposite points towards the data. Up to a factor it is the **score**, the direction in which the probability of the data rises fastest:

$$\nabla_x \ln p(x_t) \approx -\,\varepsilon_\theta(x_t,t)/\sqrt{1-\bar\alpha_t}$$

The network was only asked to spot noise, and it has learned, at every noise level, which way to walk. [[Diffusion Sampling]] does the walking. Song and others ([2020](https://arxiv.org/abs/2011.13456)) describe diffusion from this side.

## Where it is hard

The task is uneven. With a great deal of noise, nearly the whole input is the noise, so it is easy to name, but the guess of the clean point is vague. With very little noise, the clean point is nearly visible, but the noise itself is hard to pick out. Some models therefore predict the clean point, or a blend of the two, instead. They are rearrangements of the same formula, and differ in which noise levels training pays attention to.

## Practise

<details><summary>Why choose a random t for each training example?</summary>
One network must work at every noise level, since generation passes through all of them.
</details>

<details><summary>Training error stops at 0.26. Is the network too small?</summary>
Not necessarily. Part of the error can never be removed, because the same noisy point can come from several clean points.
</details>

## Key terms

* **Noise prediction:** training a network to name the noise in its input.
* **Score:** the direction in which data becomes more probable fastest.
