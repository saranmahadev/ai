Two networks compete. The **generator** turns noise into samples; the **discriminator** tries to tell them from real data. Neither needs a probability model of the data.

**You need:** [[Variational Autoencoders]] and [[Generative vs Discriminative Models]].

![Noise goes into the generator; the discriminator receives both real and generated samples and judges them.](_figures/gan.svg)

## The forger and the examiner

The forger makes a picture, the examiner says real or fake, and the forger learns from how the examiner decided. Each improvement by one raises the bar for the other. The forger never sees a real picture directly.

## The game

$$\min_G \max_D\; E_{x}[\ln D(x)] + E_z[\ln(1 - D(G(z)))]$$

For a fixed generator with distribution q, the best discriminator is D*(x) = p(x) / (p(x) + q(x)). Putting it back shows the generator is minimising the **Jensen–Shannon divergence** between p and q, which is zero only when they match (Goodfellow and others, [2014](https://arxiv.org/abs/1406.2661)).

In practice the generator maximises ln D(G(z)) instead, which gives stronger gradients early on.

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
sig = lambda z: 1 / (1 + np.exp(-np.clip(z, -30, 30)))

def gan(seed, steps=6000):
    global rng
    rng = np.random.default_rng(seed)
    G, D = MLP(2, 128, 128, 2), MLP(2, 128, 128, 1)
    for step in range(1, steps + 1):
        x = np.r_[ring(128), G(rng.normal(size=(128, 2)))]          # real, then fake
        y = np.r_[np.ones((128, 1)), np.zeros((128, 1))]
        g, _ = D.back((sig(D(x)) - y) / 128)                        # discriminator: tell them apart
        D.adam(g, 1e-3, 0.5)
        p = sig(D(G(rng.normal(size=(128, 2)))))                    # generator: be called real
        _, dx = D.back((p - 1) / 128)
        g, _ = G.back(dx)
        G.adam(g, 1e-3, 0.5)
        if step in (500, 2000, 6000):
            print(f"seed {seed}, step {step:4}: {report(G(rng.normal(size=(2000, 2))))}")

for seed in (0, 1):
    gan(seed)
```

```output
seed 0, step  500: samples on a blob 14%, blobs covered 4/8
seed 0, step 2000: samples on a blob 77%, blobs covered 6/8
seed 0, step 6000: samples on a blob 93%, blobs covered 7/8
seed 1, step  500: samples on a blob 14%, blobs covered 4/8
seed 1, step 2000: samples on a blob 80%, blobs covered 5/8
seed 1, step 6000: samples on a blob 83%, blobs covered 5/8
```

Samples are sharp where they land, but blobs can be **missing**: nothing in the loss forces the generator to cover everything. Note also how results differ between seeds.

## Reading the two seeds

Both start at 4 of 8 blobs. One reaches 7 with 93% of samples on a blob, the other stays at 5 with 83%. Same code, same data. Report several seeds, and count coverage as well as quality.

## Character

Fast to sample (one pass) and sharp; hard to train and to evaluate, since there is no likelihood. **StyleGAN** ([2018](https://arxiv.org/abs/1812.04948)) produced strikingly realistic faces.

## Practise

<details><summary>What does D output everywhere when the generator is perfect?</summary>
0.5.
</details>

## Key terms

* **Discriminator:** the network judging real against generated.
