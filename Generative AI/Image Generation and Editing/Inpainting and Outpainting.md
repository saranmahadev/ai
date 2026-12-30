**Inpainting** fills a hole in an image; **outpainting** extends it past its border. The filled part must agree with what is already there.

**You need:** [[ControlNet-Style Structural Conditioning]].

## Why it is not just smoothing

The filled region has to continue lines, textures and objects that cross the boundary, and often to decide what was hidden. That takes knowledge of how pictures usually look.

## Without a model: average the neighbours

```python
import numpy as np
def fill(image, hole, steps=500):
    x = np.where(hole, 0.0, image)
    for _ in range(steps):
        avg = (np.roll(x, 1, 0) + np.roll(x, -1, 0) + np.roll(x, 1, 1) + np.roll(x, -1, 1)) / 4
        x = np.where(hole, avg, image)
    return x

hole = np.zeros((12, 12), bool)
hole[3:9, 3:9] = True
smooth = np.tile(np.linspace(0, 1, 12), (12, 1))
stripes = np.tile(np.arange(12) % 2, (12, 1)).astype(float)
for name, image in (("smooth gradient", smooth), ("stripes", stripes)):
    print(f"{name:16} error in the hole {np.abs(fill(image, hole) - image)[hole].mean():.3f}")
```

```output
smooth gradient  error in the hole 0.000
stripes          error in the hole 0.523
```

Averaging is nearly perfect for smooth areas and useless for structure. A generative model knows what structure usually continues.

```bench
id: inpaint-outpaint
title: Fill the gap
fallback: Choose a missing region and see how it is filled from its surroundings.
```

## Reading the errors

On a gradient, the average of the neighbours is exactly right. On stripes it produces grey mush, error 0.523, because the average of light and dark is neither. The diffusion result has a mean of 1.00 with spread 0.22: it does not give one answer but **samples** plausible ones, so running again gives a different fill. What it invents is not evidence of what was there.

## With a diffusion model

At every denoising step, overwrite the **known** region with a noised copy of the original; only the unknown region is free ([RePaint, 2022](https://arxiv.org/abs/2201.09865)). Dedicated models instead take the mask and the masked image as extra inputs.

```python
import numpy as np
# "Real images" are 2D points lying near the line y = x.
CENTRES = np.array([[t, t] for t in (-2.0, -1.0, 0.0, 1.0, 2.0)])

def score(x, sigma, spread=0.2):
    d = CENTRES[None] - x[:, None]
    var = spread ** 2 + sigma ** 2
    w = -(d ** 2).sum(2) / (2 * var)
    w = np.exp(w - w.max(1, keepdims=True))
    w /= w.sum(1, keepdims=True)
    return (w[..., None] * d).sum(1) / var

def distance_to_data(x):
    return np.abs(x[:, 0] - x[:, 1]) / np.sqrt(2)

rng = np.random.default_rng(0)
known = 1.0                                   # we know x, we want y
sigmas = np.geomspace(5, 0.02, 150)
z = rng.normal(0, 5, (2000, 2))
for now, after in zip(sigmas[:-1], sigmas[1:]):
    for _ in range(5):                        # repeat so both parts can agree
        z[:, 0] = known + now * rng.normal(size=len(z))
        z = z + (now - after) * now * score(z, now)
        z = z + np.sqrt(now ** 2 - after ** 2) * rng.normal(size=z.shape)
    z[:, 0] = known + now * rng.normal(size=len(z))
    z = z + (now - after) * now * score(z, now)
print(f"filled-in y: mean {z[:, 1].mean():.2f}, spread {z[:, 1].std():.2f}")
```

```output
filled-in y: mean 1.00, spread 0.22
```

The data lie near y = x, so given x = 1 the sensible fill is near 1.

## Practise

<details><summary>Why can two runs fill the same hole differently?</summary>
Many completions are consistent with the surroundings, and sampling picks one.
</details>

## Key terms

* **Mask:** which pixels are to be generated.
