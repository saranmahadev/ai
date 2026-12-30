A **diffusion model** is trained on one simple task: given a data point with noise added, **predict the noise**. Repeating small noise removal then turns pure noise into data.

**You need:** [[Normalizing Flows]] and [[Variational Autoencoders]].

![A ring of eight blobs gradually dissolves into shapeless noise as noise is added.](_figures/diffusion.svg)

## The idea in one picture

Drop ink into water and it spreads until nothing of the drop's shape remains. Spreading is easy. If you could learn, at every moment, which way each bit of ink had just moved, you could run the film backwards.

## The forward process

Destroying data needs no learning. At each step shrink slightly and add a little Gaussian noise:

$$x_t = \sqrt{1-\beta_t}\,x_{t-1} + \sqrt{\beta_t}\,\varepsilon$$

The steps combine, so any time can be reached in one jump, with ᾱₜ the product of (1 − β):

$$x_t = \sqrt{\bar\alpha_t}\,x_0 + \sqrt{1-\bar\alpha_t}\,\varepsilon$$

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
T = 100
beta = np.linspace(1e-4, 0.1, T)                       # noise added at each step
alpha_bar = np.cumprod(1 - beta)                       # signal remaining after t steps

def features(x, t):
    """The noisy point and the time, encoded with a few waves."""
    f = np.array([1, 2, 4, 8]) * np.pi * t[:, None] / T
    return np.c_[x, t / T, np.sin(f), np.cos(f)]

for t in (0, 25, 50, 99):
    print(f"t={t:2}: signal weight {np.sqrt(alpha_bar[t]):.2f}   noise weight {np.sqrt(1 - alpha_bar[t]):.2f}")
```

```output
t= 0: signal weight 1.00   noise weight 0.01
t=25: signal weight 0.85   noise weight 0.53
t=50: signal weight 0.52   noise weight 0.86
t=99: signal weight 0.07   noise weight 1.00
```

```bench
id: diffusion-noise
title: Add noise step by step
fallback: Move through time and watch data turn into noise.
```

## The training objective

Draw a data point, a time t and noise ε; form xₜ; ask the network for ε:

$$L = E_{x_0,t,\varepsilon}\,\big\lVert \varepsilon - \varepsilon_\theta(x_t, t)\big\rVert^2$$

It is ordinary regression: no opponent, no restriction on the architecture.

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

The error cannot reach zero: from a very noisy point it is impossible to know exactly what was added. The best the network can do is the **average** noise consistent with xₜ.

## Reading the errors

The weights table shows the signal fading from 1.00 to 0.07 while noise rises to 1.00. The network's error falls from 1.86 to 0.26. At small t the noise is tiny and hard to tell from the data; at large t it is almost the whole input and easy to guess. One network handles all levels because t is given to it.

## What the prediction means

That average points away from where data is likely. Up to a factor it is the **score**, the gradient of the log-density:

$$\nabla_x \ln p(x_t) \approx -\,\varepsilon_\theta(x_t,t)/\sqrt{1-\bar\alpha_t}$$

So the network has learned, at every noise level, which direction leads towards the data. [[Diffusion Sampling]] follows it.

![A clean point is turned step by step into pure noise by a fixed rule. Going back, a trained network removes a little noise at each step.](_figures/diffusion-chain.svg)

## One training example, followed

Here is everything that happens to a single point at one time step.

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

The training loss is the squared gap between the network's noise and the true noise. Nothing else is asked of it. The last line shows why that is enough: once you have a guess of the noise, rearranging the jump formula gives a guess of the clean point. Here the guess is well off, and for a good reason: the noise happened to push the point away from its own blob at (2, 0) and towards the blob up and to the right, near (1.4, 1.4). From (0.61, 0.86) alone, coming from that blob is the more plausible story. The network cannot be exact, since many different clean points and noises lead to the same noisy point; it can only weigh them.

## Why the steps combine into one jump

Two small steps each shrink the signal and add independent Gaussian noise. The shrink factors multiply, and independent Gaussians add by their **variances**, giving another single Gaussian. Repeat this t times and the signal is scaled by √ᾱₜ with noise variance 1 − ᾱₜ. This shortcut is what makes training cheap: any noise level is one line of arithmetic away, with no need to simulate the steps before it.

## A schedule that stops too early

Generation starts from pure noise, so the forward process must actually end there.

```python
for name, top in (("noise up to 0.1", 0.1), ("noise up to 0.02", 0.02)):
    left = np.cumprod(1 - np.linspace(1e-4, top, 100))[-1]
    print(f"{name:17} signal weight left at the last step: {np.sqrt(left):.2f}")
```

```output
noise up to 0.1   signal weight left at the last step: 0.07
noise up to 0.02  signal weight left at the last step: 0.60
```

With the gentler schedule over only 100 steps, the last step still carries a large share of the original point. The network never learns what to do with pure noise, yet that is exactly what it is given at the start of generation. A schedule must be chosen together with the number of steps.

Sources: Sohl-Dickstein and others, [2015](https://arxiv.org/abs/1503.03585); Ho, Jain and Abbeel, [DDPM](https://arxiv.org/abs/2006.11239) (2020); Song and others, [score-based models](https://arxiv.org/abs/2011.13456) (2020).

## Practise

<details><summary>Why choose a random t for each training example?</summary>
One network must work at every noise level.
</details>

## Key terms

* **Noise schedule:** how much noise each step adds.
* **Score:** the direction in which data becomes more probable.
