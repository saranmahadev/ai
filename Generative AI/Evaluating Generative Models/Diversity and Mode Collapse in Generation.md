A generator can produce excellent samples that are **all alike**. Quality and variety must be measured separately.

**You need:** [[Distributional Metrics (FID, Inception Score and CLIP Score)]].

## Two questions

Precision asks: are the outputs realistic? Coverage asks: does the generator produce all the kinds of thing that exist? A single score mixes them.

## Precision and coverage

```python
import numpy as np
rng = np.random.default_rng(0)
centres = 3 * np.array([[np.cos(a), np.sin(a)] for a in np.arange(8) * np.pi / 4])

def measure(x):
    d = np.linalg.norm(x[:, None] - centres[None], axis=2)
    good = d.min(1) < 0.5
    covered = len(set(d.argmin(1)[good]))
    return f"on a mode {good.mean():.0%}, modes covered {covered}/8"

def sample(modes, noise):
    return centres[rng.choice(modes, 1000)] + rng.normal(0, noise, (1000, 2))

print("healthy:   ", measure(sample(range(8), 0.2)))
print("collapsed: ", measure(sample([0, 1], 0.05)))
print("sloppy:    ", measure(sample(range(8), 1.0)))
```

```output
healthy:    on a mode 96%, modes covered 8/8
collapsed:  on a mode 100%, modes covered 2/8
sloppy:     on a mode 14%, modes covered 8/8
```

The collapsed model has **perfect precision** and poor coverage.

```bench
id: mode-collapse-diversity
title: Quality against variety
fallback: Change how many modes a generator covers and watch precision and diversity.
```

## Reading the three generators

Healthy: 96% of samples lie on a real mode and all 8 modes appear. Collapsed: every sample is good and 6 of the 8 kinds never occur, which looking at a handful of samples would not reveal. Sloppy: all kinds appear and most samples are poor.

## Causes

GAN training can settle on a few outputs ([[Training Instabilities in GANs]]). Low temperature, strong [[Classifier-Free Guidance|guidance]] and preference tuning also narrow what a model says or draws.

## Test it

Ask for many samples of the same open prompt and look: the same face, the same opening sentence, the same three names.

## Practise

<details><summary>Is low diversity always a problem?</summary>
No. For extraction or arithmetic there should be one answer.
</details>

## Key terms

* **Mode:** one of the distinct kinds of thing in the data.
