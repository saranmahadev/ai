The **transpose** flips a matrix over its diagonal, the **identity** is the matrix that changes nothing, and the **inverse** undoes another matrix. Not every matrix has one.

**You need:** [[Matrix Multiplication]].

## Transpose

Rows become columns: (Aᵀ)ᵢⱼ = Aⱼᵢ. A matrix equal to its own transpose is **symmetric**. The order reverses under transposing: (AB)ᵀ = BᵀAᵀ.

The dot product can be written aᵀb, and AᵀA collects the dot products of all pairs of columns.

```python
import numpy as np
A = np.array([[1, 2], [3, 4], [5, 6]])
print(A.T)
print(A.T @ A)
```

```output
[[1 3 5]
 [2 4 6]]
[[35 44]
 [44 56]]
```

AᵀA is always symmetric, whatever A is.

## Identity and inverse

I has ones on the diagonal and zeros elsewhere, and AI = IA = A. The inverse A⁻¹ satisfies A⁻¹A = I. For a 2 × 2 matrix:

the inverse of [[a, b], [c, d]] is [[d, −b], [−c, a]] divided by ad − bc.

If ad − bc = 0 there is none: the matrix squashes the plane, and squashing cannot be undone.

```python
M = np.array([[2, 1], [1, 1]])
M_inv = np.linalg.inv(M)
print(M_inv, "\n", M_inv @ M)
try:
    np.linalg.inv(np.array([[1, 2], [2, 4]]))
except np.linalg.LinAlgError as error:
    print("no inverse:", error)
```

```output
[[ 1. -1.]
 [-1.  2.]]
 [[1. 0.]
 [0. 1.]]
no inverse: Singular matrix
```

Undoing two steps reverses their order: (AB)⁻¹ = B⁻¹A⁻¹.

## Orthogonal matrices

If the columns are unit vectors at right angles to each other, then QᵀQ = I, so the inverse is simply the transpose. These are rotations and reflections, which keep all lengths and angles.

## Undo, when it can be undone

A rotation can be undone by rotating back. Flattening the plane onto a line cannot, since many different points landed on the same spot and nothing records which was which.

## In practice, do not invert

To solve Ax = b, use a solver. It does less work and loses less accuracy than forming A⁻¹ ([[Solving Linear Systems]]).

## Practise

<details><summary>If A is 3 × 5, what shape is Aᵀ A?</summary>
5 × 5.
</details>

## Key terms

* **Symmetric:** equal to its transpose.
* **Singular:** having no inverse.
* **Orthogonal matrix:** one whose inverse is its transpose.
