Vectors are **independent** when none can be built from the others. A **basis** is an independent set that spans the whole space: the smallest set of building blocks, giving every point exactly one address.

**You need:** [[Linear Combinations and Span]].

## No spare parts

The vectors are independent when the only way to mix them to zero is with all amounts zero. If another way exists, one of them is redundant.

(1, 2) and (2, 4) are dependent, since 2 × (1, 2) − (2, 4) = 0.

```python
import numpy as np
for vectors in ([[1, 2], [2, 4]], [[1, 0], [1, 1]], [[1, 0], [0, 1], [3, 5]]):
    rank = int(np.linalg.matrix_rank(np.array(vectors)))
    print(vectors, "independent" if rank == len(vectors) else "dependent", "- dimension of span:", rank)
```

```output
[[1, 2], [2, 4]] dependent - dimension of span: 1
[[1, 0], [1, 1]] independent - dimension of span: 2
[[1, 0], [0, 1], [3, 5]] dependent - dimension of span: 2
```

Three vectors in a plane are always dependent.

## Why exactly one address

If a point had two addresses in the same basis, subtracting them would give a way of mixing the basis vectors to zero with amounts not all zero, which independence forbids.

## Basis and dimension

Every basis of a space has the same number of vectors: its **dimension**. (1, 0), (0, 1) is the standard basis of the plane, but it is not the only one.

## Coordinates depend on the basis

The point (5, 4) in the basis (1, 0), (1, 1) is one of the first and four of the second.

```python
B = np.array([[1, 1],
              [0, 1]])          # basis vectors are the columns
point = np.array([5, 4])
coordinates = np.linalg.solve(B, point)
print(coordinates, B @ coordinates)
```

```output
[1. 4.] [5. 4.]
```

Same point, different address. Choosing a good basis is often the whole trick: in a basis aligned with the data, a few coordinates carry nearly everything ([[SVD and PCA]]).

## Redundant features

Height in centimetres and height in inches are dependent. A linear model cannot decide how to share the weight between them, and its solution is not unique.

## Practise

<details><summary>Can a basis of 3D space contain four vectors?</summary>
No: four vectors in 3D are always dependent.
</details>

## Key terms

* **Independent:** no vector is a combination of the others.
* **Basis:** an independent spanning set.
* **Dimension:** the number of vectors in a basis.
