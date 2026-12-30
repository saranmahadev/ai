Generating 3D means producing something that looks right **from every viewpoint**.

**You need:** [[ControlNet-Style Structural Conditioning]].

## Ways to represent a shape

| Representation | Stores |
| --- | --- |
| mesh | vertices and triangles |
| signed distance field | distance to the surface at any point |
| radiance field (NeRF) | colour and density at any point |
| Gaussian splats | many small coloured blobs |

## Why represent a shape as a function

The value at a point is its distance to the surface, negative inside. Combining shapes is then arithmetic: the minimum of two distances is their union, and a soft minimum blends them with a smooth join.

## Signed distance: shapes as functions

```python
import numpy as np
sphere = lambda p, c, r: np.linalg.norm(p - c) - r            # negative inside

def smooth_union(a, b, k=0.3):
    h = max(k - abs(a - b), 0) / k
    return min(a, b) - h * h * k / 4

p = np.array([0.0, 0.0])
a, b = sphere(p, np.array([-0.6, 0]), 0.5), sphere(p, np.array([0.6, 0]), 0.5)
print(f"distances {a:.2f} and {b:.2f} → union {min(a, b):.3f}, smooth union {smooth_union(a, b):.3f}")
```

```output
distances 0.10 and 0.10 → union 0.100, smooth union 0.025
```

```bench
id: sdf-blend-3d
title: Melt two shapes
fallback: Move two shapes and change how smoothly they merge.
```

## Rendering a radiance field

A pixel's colour is gathered along a ray; dense points block what is behind them ([NeRF, 2020](https://arxiv.org/abs/2003.08934)):

```python
density = np.array([0.0, 0.1, 3.0, 3.0, 0.2])             # five points along a ray, near to far
colour = np.array([0.0, 0.2, 0.9, 0.9, 0.1])
alpha = 1 - np.exp(-density * 0.5)
through = np.cumprod(np.r_[1, 1 - alpha[:-1]])            # light still getting past
weights = through * alpha
print("weights along the ray:", np.round(weights, 2).tolist())
print(f"pixel value: {weights @ colour:.2f}")
```

```output
weights along the ray: [0.0, 0.05, 0.74, 0.16, 0.0]
pixel value: 0.82
```

The first solid surface dominates. Because every step is differentiable, the field can be fitted from photographs. [Gaussian splatting](https://arxiv.org/abs/2308.04079) renders much faster.

## Reading the ray

Samples along the ray get weights 0, 0.05, 0.74, 0.16 and 0. Most of the colour comes from the third, where density first becomes high; a little comes from behind it, and nothing from empty space. To fit a scene, the densities and colours are adjusted until rendered rays match the photographs.

## Generating from text

[DreamFusion (2022)](https://arxiv.org/abs/2209.14988) optimises a 3D model until its renders look right to a 2D diffusion model. It is slow and can produce faces on several sides; newer methods generate several consistent views or predict 3D directly.

## Practise

<details><summary>Why does a mesh from a generator often need cleaning?</summary>
Extracted surfaces can have uneven triangles, holes and no sensible structure for animation.
</details>

## Key terms

* **Radiance field:** a function giving colour and density at each point in space.
