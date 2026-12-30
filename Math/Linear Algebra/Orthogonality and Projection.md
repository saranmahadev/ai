The **projection** of a onto a line is the point on the line closest to a, its shadow. What is left over is at right angles to the line. This one fact lies under least squares and dimensionality reduction.

**You need:** [[Dot Product]] and [[Norms and Distance]].

## The shadow formula

![Vector a, its projection onto the direction of b, and the residual at a right angle to b.](_figures/projection.svg)

We want the multiple tb for which the leftover a − tb is orthogonal to b: (a − tb) · b = 0. So

t = (a · b) / (b · b)

The right angle also makes it the **closest** point: moving along the line from the shadow adds, by Pythagoras, a second leg to the distance.

```python
import numpy as np
a, b = np.array([3.0, 4.0]), np.array([1.0, 1.0])
shadow = (a @ b) / (b @ b) * b
rest = a - shadow
print(shadow, rest, rest @ b)
print(a @ a, shadow @ shadow + rest @ rest)
```

```output
[3.5 3.5] [-0.5  0.5] 0.0
25.0 25.0
```

## The shadow picture

At noon a slanted stick casts a shadow straight down onto the ground. The shadow is the part of the stick that lies along the ground; what is left points straight up and has nothing to do with the ground.

## Orthonormal bases

If basis vectors are unit length and mutually orthogonal, coordinates are plain dot products. No system to solve.

**Gram–Schmidt** makes such a basis from any independent set: take each vector, subtract its shadows on those already done, and scale to length 1.

```python
def gram_schmidt(vectors):
    basis = []
    for v in np.array(vectors, dtype=float):
        for q in basis:
            v = v - (v @ q) * q
        basis.append(v / np.linalg.norm(v))
    return np.array(basis)

Q = gram_schmidt([[3, 1], [2, 2]])
print(np.round(Q, 4))
print(np.round(Q @ Q.T, 6))
```

```output
[[ 0.9487  0.3162]
 [-0.3162  0.9487]]
[[1. 0.]
 [0. 1.]]
```

## Onto a plane or more

To project onto the span of several columns of A, apply P = A(AᵀA)⁻¹Aᵀ. Projecting twice changes nothing: P² = P.

```python
A = np.array([[1.0, 0.0], [0.0, 1.0], [0.0, 0.0]])
P = A @ np.linalg.inv(A.T @ A) @ A.T
print(P @ np.array([2.0, 3.0, 5.0]), np.allclose(P @ P, P))
```

```output
[2. 3. 0.] True
```

## Practise

<details><summary>What is the projection of (3, 4) onto the x-axis?</summary>
(3, 0).
</details>

## Key terms

* **Projection:** the closest point within a line or subspace.
* **Orthonormal:** unit vectors at right angles to each other.
* **Residual:** what the projection leaves out.
