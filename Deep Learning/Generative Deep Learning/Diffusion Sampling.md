Generation starts from pure noise and removes it bit by bit with the trained noise predictor. How the steps are taken decides speed and quality.

**You need:** [[Diffusion Models]] and [[Variational Autoencoders]].

## Why not jump straight to the answer

From pure noise, the best single guess of the clean point is the average of all the data, here the middle of the ring, where there is no data at all. Taking small steps lets the sample commit gradually to one blob.

## DDPM: one small random step at a time

$$x_{t-1} = \frac{1}{\sqrt{1-\beta_t}}\Big(x_t - \frac{\beta_t}{\sqrt{1-\bar\alpha_t}}\,\varepsilon_\theta\Big) + \sqrt{\beta_t}\,z$$

## DDIM: fewer, deterministic steps

First estimate the clean point, then jump to an earlier noise level:

$$\hat x_0 = \frac{x_t - \sqrt{1-\bar\alpha_t}\,\varepsilon_\theta}{\sqrt{\bar\alpha_t}},\qquad x_s = \sqrt{\bar\alpha_s}\,\hat x_0 + \sqrt{1-\bar\alpha_s}\,\varepsilon_\theta$$

No fresh noise is added, so the same starting noise always gives the same output, and steps can be skipped ([DDIM](https://arxiv.org/abs/2010.02502), 2020).

## Try both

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

The model, trained as in [[Diffusion Models]]:

```python
T = 100
beta = np.linspace(1e-4, 0.1, T)                       # noise added at each step
alpha_bar = np.cumprod(1 - beta)                       # signal remaining after t steps

def features(x, t):
    """The noisy point and the time, encoded with a few waves."""
    f = np.array([1, 2, 4, 8]) * np.pi * t[:, None] / T
    return np.c_[x, t / T, np.sin(f), np.cos(f)]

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

def ddpm(n=2000):
    x = rng.normal(size=(n, 2))
    for t in range(T - 1, -1, -1):
        e = net(features(x, np.full(n, t)))
        x = (x - beta[t] / np.sqrt(1 - alpha_bar[t]) * e) / np.sqrt(1 - beta[t])
        if t:
            x += np.sqrt(beta[t]) * rng.normal(size=x.shape)
    return x

def ddim(steps, x):
    times = np.linspace(T - 1, 0, steps).astype(int)
    for i, t in enumerate(times):
        e = net(features(x, np.full(len(x), t)))
        x0 = (x - np.sqrt(1 - alpha_bar[t]) * e) / np.sqrt(alpha_bar[t])
        s = alpha_bar[times[i + 1]] if i + 1 < steps else 1.0
        x = np.sqrt(s) * x0 + np.sqrt(1 - s) * e
    return x

print(f"DDPM, 100 steps: {report(ddpm())}")
start = rng.normal(size=(2000, 2))
for steps in (2, 5, 10, 20, 100):
    print(f"DDIM, {steps:3} steps: {report(ddim(steps, start))}")
```

```output
step    0: noise prediction error 1.86
step 2000: noise prediction error 0.41
step 7999: noise prediction error 0.26
DDPM, 100 steps: samples on a blob 94%, blobs covered 8/8
DDIM,   2 steps: samples on a blob 0%, blobs covered 0/8
DDIM,   5 steps: samples on a blob 42%, blobs covered 8/8
DDIM,  10 steps: samples on a blob 83%, blobs covered 8/8
DDIM,  20 steps: samples on a blob 91%, blobs covered 8/8
DDIM, 100 steps: samples on a blob 94%, blobs covered 8/8
```

DDIM reaches nearly the same quality with far fewer steps, but too few jumps overshoot.

## Reading the step counts

With 2 steps no sample lands on a blob, for the reason above. At 5 all blobs are covered but only 42% of samples are on one, at 10 it is 83%, and by 20 it is close to the 100-step result. The last 80 steps buy 3 points.

## One DDIM step, followed

```python
x = np.array([[1.0, 1.0]])                       # some noisy point half way through
t, s = 50, 40
e = net(features(x, np.array([t])))
x0 = (x - np.sqrt(1 - alpha_bar[t]) * e) / np.sqrt(alpha_bar[t])
nxt = np.sqrt(alpha_bar[s]) * x0 + np.sqrt(1 - alpha_bar[s]) * e
print("predicted noise      ", np.round(e[0], 2))
print("estimated clean point", np.round(x0[0], 2))
print("point at step 40     ", np.round(nxt[0], 2))
```

```output
predicted noise       [0.57 0.6 ]
estimated clean point [0.99 0.94]
point at step 40      [1.08 1.07]
```

The network supplies only the first line. The second line rearranges the noising formula to ask "if that was the noise, what was the clean point?". The third adds back the right amount of noise for the earlier time. Then the whole thing repeats from the new point, with a better view.

## Checking the one-jump claim

```python
noise = np.random.default_rng(1).normal(size=(2000, 2))       # pure noise, as at the start
e = net(features(noise, np.full(2000, T - 1)))
x0_guess = (noise - np.sqrt(1 - alpha_bar[T - 1]) * e) / np.sqrt(alpha_bar[T - 1])
print("one jump:", report(x0_guess))
print("typical distance from the centre:", round(float(np.median(np.linalg.norm(x0_guess, axis=1))), 2), " (blobs sit at 2.0)")
```

```output
one jump: samples on a blob 0%, blobs covered 0/8
typical distance from the centre: 0.71  (blobs sit at 2.0)
```

Asked to go from pure noise to data in one go, the model's estimates miss the blobs: at this noise level it can only answer with something like an average of what it has seen. The estimate becomes sharp only as the point itself becomes less noisy.

## Why steps cost

Each step is a full pass of the network. For large image models that is the main expense, so much work goes into needing fewer: better solvers, and **distilling** a many-step model into a few-step one.

## Steering

To generate "a red bicycle", the network also receives the condition. **Classifier-free guidance** compares predictions with and without it and exaggerates the difference ([Ho and Salimans, 2022](https://arxiv.org/abs/2207.12598)); see [[Generative AI]].

## Practise

<details><summary>Which sampler gives the same output for the same starting noise?</summary>
DDIM, as defined here.
</details>

## Key terms

* **Sampler:** the rule for stepping from noise to data.
