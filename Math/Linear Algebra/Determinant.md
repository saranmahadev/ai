The **determinant** of a square matrix says by what factor it scales area (or volume). Zero means space is flattened, and a negative sign means orientation is flipped.

**You need:** [[Matrices as Transformations]] and [[Transpose, Identity and Inverse]].

## The area of the image

The unit square maps to the parallelogram built on the two columns. Its signed area is

det [[a, b], [c, d]] = ad − bc

| Matrix | det | Effect |
| --- | --- | --- |
| stretch by 2 and 3 | 6 | areas × 6 |
| shear | 1 | shape changes, area does not |
| swap the axes | −1 | mirror image |
| second column twice the first | 0 | collapse to a line |

```python
import numpy as np

def shoelace(points):
    x, y = np.array(points).T
    return float(0.5 * (x @ np.roll(y, -1) - y @ np.roll(x, -1)))

M = np.array([[2.0, 0.5], [0.5, 1.5]])
square = np.array([[0, 0], [1, 0], [1, 1], [0, 1]])
print(shoelace(square @ M.T), round(float(np.linalg.det(M)), 6))
```

```output
2.75 2.75
```

## Zero means information lost

If the unit square is squashed to a line, its area is zero, and points that were different now coincide. That is why det = 0 and "no inverse" are the same statement.

## Rules

* det(AB) = det(A) det(B): scale factors multiply.
* det(Aᵀ) = det(A).
* det(A⁻¹) = 1/det(A).
* A has an inverse exactly when det(A) ≠ 0.
* For an n × n matrix, det(cA) = cⁿ det(A).

## A poor test of "nearly singular"

In floating point, a determinant near zero does not by itself mean trouble.

```python
tiny = 0.001 * np.eye(5)
print(f"{np.linalg.det(tiny):.0e}", float(np.linalg.cond(tiny)))
```

```output
1e-15 1.0
```

That matrix is perfectly easy to invert, though its determinant is about 10⁻¹⁵. The **condition number** is the better measure ([[Solving Linear Systems]]).

## Where it appears

Probability densities pick up a factor of |det| when variables are changed, which is the foundation of **normalising flows**, and the multivariate Gaussian has a determinant in its formula.

## Practise

<details><summary>det(A) = 3 for a 3 × 3 matrix. What is det(2A)?</summary>
8 × 3 = 24.
</details>

## Key terms

* **Determinant:** the signed volume-scaling factor.
