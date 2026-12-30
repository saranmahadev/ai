A **matrix** is a grid of numbers. Multiplying a vector by it **transforms** the vector: stretching, rotating, flipping or shearing the whole space at once. The columns say where the basis arrows land.

**You need:** [[Vector Operations]], [[Linear Combinations and Span]] and [[Linear Independence and Basis]].

## Follow two arrows

For A with columns (a, c) and (b, d):

A(x, y) = x (a, c) + y (b, d) = (ax + by, cx + dy)

The vector x(1, 0) + y(0, 1) becomes the same mix of the two columns. Know where (1, 0) and (0, 1) go and you know everything.

![The unit square on the left and its image under the matrix with columns 2, 0.5 and 0.5, 1.5 on the right, a parallelogram.](_figures/transform.svg)

This works because the map is **linear**: A(u + v) = Au + Av and A(cv) = cAv. Grid lines stay straight and evenly spaced, and the origin stays put.

## Read the columns first

To understand any 2 × 2 matrix, look at its two columns and picture the arrows (1, 0) and (0, 1) moving there. The grid follows them. This takes seconds and tells you more than the four numbers do.

## A small catalogue

```python
import numpy as np
point = np.array([3, 4])
transforms = {
    "stretch x": [[2, 0], [0, 1]],
    "rotate 90": [[0, -1], [1, 0]],
    "reflect":   [[1, 0], [0, -1]],
    "shear":     [[1, 1], [0, 1]],
    "project":   [[1, 0], [0, 0]],
}
for name, M in transforms.items():
    print(f"{name:10}", np.array(M) @ point)
```

```output
stretch x  [6 4]
rotate 90  [-4  3]
reflect    [ 3 -4]
shear      [7 4]
project    [3 0]
```

The last one flattens the plane onto a line, and cannot be undone.

## Warp it

```bench
id: grid-warper
title: Warp the grid with a matrix
fallback: Sliders for the four numbers of a 2 by 2 matrix draw the original and the transformed grid; presets give stretch, rotation, shear and flip.
```

**Try this**

1. Change only the first column and watch where (1, 0) lands.
2. Make the columns point along one line.
3. Find a matrix that changes shape but not area.

## Between different dimensions

A 3 × 2 matrix takes 2 numbers and gives 3; a 2 × 3 one does the reverse and must lose something. A **layer** of a neural network is such a matrix, followed by a shift and a non-linear function.

## Practise

<details><summary>Which matrix doubles every vector?</summary>
The one with 2 on the diagonal and 0 elsewhere.
</details>

## Key terms

* **Linear map:** one that preserves addition and scaling.
* **Matrix:** the table of where the basis vectors land.
