Generators turn a vector into an output. Moving smoothly between two vectors morphs one output into another, and some **directions** carry a meaning.

**You need:** [[Variational Autoencoders]].

## Why high dimensions are odd

A random point with thousands of independent Gaussian coordinates almost always lies close to a sphere of radius √d. Two random points are nearly at right angles, so halfway along the straight line between them is well inside that sphere.

## Straight lines go through unlikely places

Random Gaussian vectors in many dimensions all have nearly the same length. The midpoint of a straight line is shorter, a place the model rarely saw:

```python
import numpy as np
rng = np.random.default_rng(0)
a, b = rng.normal(size=(2, 4096))

def lerp(t):
    return (1 - t) * a + t * b

def slerp(t):
    angle = np.arccos(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
    return (np.sin((1 - t) * angle) * a + np.sin(t * angle) * b) / np.sin(angle)

print(f"lengths of the ends:  {np.linalg.norm(a):.1f}  {np.linalg.norm(b):.1f}")
print(f"straight midpoint:    {np.linalg.norm(lerp(0.5)):.1f}")
print(f"spherical midpoint:   {np.linalg.norm(slerp(0.5)):.1f}")
```

```output
lengths of the ends:  63.9  64.2
straight midpoint:    45.2
spherical midpoint:   64.1
```

**Spherical** interpolation keeps the length typical ([White, 2016](https://arxiv.org/abs/1609.04468)).

```bench
id: latent-interpolation
title: Two paths
fallback: Slide between two points along a straight line and along a curve and compare their lengths.
```

## Reading the lengths

The ends have length about 64. The straight midpoint is 45.2, which is 64/√2, as expected for two perpendicular vectors. The spherical midpoint stays at 64.1. In images, the straight version often looks washed out or average; the spherical one looks like a plausible picture.

## Directions with meaning

The average vector of examples with a property minus the average without it gives a direction; adding it changes that property. It is rarely clean: moving "age" may move glasses too, because they were correlated in the training data.

## Practise

<details><summary>Why is this less of a problem in two dimensions?</summary>
There, random points have very different lengths, and midpoints are common.
</details>

## Key terms

* **Latent space:** the space of vectors a generator decodes from.
