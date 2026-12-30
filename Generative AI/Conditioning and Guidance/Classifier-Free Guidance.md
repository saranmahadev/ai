Train **one** diffusion model both with and without the condition. At generation, take the difference between the two predictions and **exaggerate** it.

**You need:** [[Classifier Guidance]].

![Start from the unconditional direction, and step past the conditional one.](_figures/cfg.svg)

## Derivation

Rearranging Bayes' theorem, the classifier's gradient is the difference of two scores:

$$\nabla_x \log p(y \mid x) = \nabla_x \log p(x \mid y) - \nabla_x \log p(x)$$

Substitute into classifier guidance with strength g:

$$\tilde{s} = s_{\text{uncond}} + g\,(s_{\text{cond}} - s_{\text{uncond}})$$

No classifier appears. g = 0 ignores the condition, g = 1 is ordinary conditional sampling, g > 1 goes further. Training one model for both is simple: **drop the condition** at random for some examples.

```bench
id: cfg-extrapolate
title: Past the condition
fallback: Change the guidance value and see where the combined direction points.
```

## The picture to hold

The model makes two predictions: where to go with no instruction, and where to go with the prompt. The difference between them is "what the prompt changes". Guidance adds several times that difference.

## What it does to the samples

Two classes of 2D data; the wanted one has two clusters. Sampling with exact scores:

```python
import numpy as np

# Two classes of 2D data, each a mixture of round Gaussians: (centre, class)
MODES = np.array([[2.0, 1.5], [2.0, -1.5], [-1.0, 0.0]])
CLASS = np.array([0, 0, 1])
SPREAD = 0.5

def score(x, sigma, cls=None):
    """Exact gradient of log density of the data after adding noise of size sigma."""
    keep = np.ones(3, bool) if cls is None else CLASS == cls
    var = SPREAD ** 2 + sigma ** 2
    d = MODES[keep][None] - x[:, None]                        # (samples, modes, 2)
    logp = -(d ** 2).sum(2) / (2 * var)
    r = np.exp(logp - logp.max(1, keepdims=True))
    r /= r.sum(1, keepdims=True)
    return (r[..., None] * d).sum(1) / var

def sample(guidance, cls=0, n=4000, steps=100):
    rng = np.random.default_rng(0)
    sigmas = np.geomspace(10, 0.02, steps)
    x = rng.normal(0, 10, (n, 2))                             # start from pure noise
    for now, after in zip(sigmas[:-1], sigmas[1:]):
        uncond, cond = score(x, now), score(x, now, cls)
        s = uncond + guidance * (cond - uncond)
        x = x + (now - after) * now * s                       # one denoising step
    return x

for g in (0, 1, 3, 8):
    x = sample(g)
    d = np.linalg.norm(x[:, None] - MODES[None], axis=2)
    in_class = (CLASS[d.argmin(1)] == 0).mean()
    chosen = x[CLASS[d.argmin(1)] == 0]
    print(f"g = {g}: in the wanted class {in_class:.0%}, mean x {chosen[:, 0].mean():.2f}, spread across {chosen[:, 0].std():.2f}")
```

```output
g = 0: in the wanted class 63%, mean x 1.96, spread across 0.49
g = 1: in the wanted class 100%, mean x 1.90, spread across 0.49
g = 3: in the wanted class 100%, mean x 2.25, spread across 0.32
g = 8: in the wanted class 100%, mean x 2.63, spread across 0.23
```

Read the rows:

* **g = 0** ignores the request.
* **g = 1** samples the class faithfully.
* **Larger g** pushes samples away from the other class, **past** where the real data is, and **narrows** their variety.

That is the trade between following the prompt and diversity. Image generators expose it as "guidance scale"; very high values give over-saturated, samey pictures.

## Why the mean moves

At g = 0 only 63% of samples land in the wanted class, the share that class has in the data. At g = 1 all do, with the data's own mean (about 1.9) and spread (0.49). Beyond that, the mean keeps moving to 2.63 while the spread shrinks to 0.23: the samples are no longer more correct, only more extreme and more alike. Choose the scale by looking at both fidelity to the prompt and variety.

## Cost

Each step needs **two** model evaluations. Distilled models learn to do it in one.

## Practise

<details><summary>What does a negative prompt do?</summary>
It replaces the unconditional prediction with one conditioned on what you do not want, so the step moves away from it.
</details>

## Key terms

* **Guidance scale:** how far to extrapolate along the conditional difference.
