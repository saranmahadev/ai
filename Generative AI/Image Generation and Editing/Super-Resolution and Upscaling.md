Make an image larger **and sharper**. The catch: the lost detail is not there, so something must be invented.

**You need:** [[Text-to-Image Pipelines]].

## What "ill-posed" means here

Shrinking throws information away. Many different sharp images shrink to the same small one, so upscaling is a choice among them, guided by what images are usually like.

## Many originals, one small image

```python
import numpy as np
shrink = lambda x: x.reshape(-1, 2).mean(1)            # average each pair
a = np.array([10, 10, 50, 50], float)
b = np.array([0, 20, 40, 60], float)
print(shrink(a), shrink(b), "identical small versions:", np.array_equal(shrink(a), shrink(b)))
```

```output
[10. 50.] [10. 50.] identical small versions: True
```

No method can know which was the original.

## Interpolation blurs

```python
x = np.linspace(0, 1, 64)
truth = np.where(np.sin(2 * np.pi * 6 * x) > 0, 1.0, 0.0)          # sharp stripes
small = shrink(shrink(truth))
nearest = np.repeat(small, 4)
linear = np.interp(np.arange(64), np.arange(16) * 4 + 1.5, small)
for name, y in (("nearest", nearest), ("linear", linear)):
    print(f"{name:8} mean error {np.abs(y - truth).mean():.3f}, pixels neither black nor white {np.mean((y > 0.1) & (y < 0.9)):.0%}")
```

```output
nearest  mean error 0.234, pixels neither black nor white 56%
linear   mean error 0.296, pixels neither black nor white 86%
```

```bench
id: super-resolution-upsample
title: Two ways to enlarge
fallback: Compare nearest-neighbour and bilinear enlargement of a small image.
```

## Reading the two methods

Nearest-neighbour keeps hard edges and makes blocks: 56% of pixels are in-between values. Linear interpolation smooths, with 86% in between, and here a **higher** error. Neither adds information. A learned model can produce crisp edges, and can also be crisply wrong, turning a smudge into a confident letter.

## Learned upscalers

A network trained on pairs of small and large images learns what detail usually looks like. Trained with squared error it predicts the **average** of the possibilities, which is blurry; adversarial and diffusion methods pick **one** sharp possibility ([SR3, 2021](https://arxiv.org/abs/2104.07636)).

That detail is plausible, not recovered. Do not use it to read a licence plate or diagnose from a scan.

## Practise

<details><summary>Why can a sharp result be less accurate by squared error than a blurry one?</summary>
A confident wrong edge is penalised more than a safe average.
</details>

## Key terms

* **Ill-posed:** having many answers consistent with the input.
