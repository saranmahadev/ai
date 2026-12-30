**Broadcasting** stretches a smaller array to match a larger one, so that they can be combined without copying. **Einsum** names each axis with a letter and states exactly which are multiplied and summed.

**You need:** [[Tensors and Shapes]].

## The broadcasting rule

Line the shapes up from the **right**. Two lengths are compatible if they are equal or one of them is 1. A missing axis counts as 1.

| Shapes | Result |
| --- | --- |
| (3, 4) and (4,) | (3, 4) |
| (3, 1) and (1, 4) | (3, 4) |
| (3, 4) and (3,) | error |

```python
import numpy as np
row = np.array([0, 10, 20])
col = np.array([[1], [2]])
print(row + col)
try:
    np.zeros((3, 4)) + np.zeros(3)
except ValueError:
    print("shapes (3, 4) and (3,) do not fit")
```

```output
[[ 1 11 21]
 [ 2 12 22]]
shapes (3, 4) and (3,) do not fit
```

## How one number serves a whole row

Adding a row of four to a table of three rows behaves as if the row were copied three times, without using the memory. Convenient, and the reason a wrong shape may not raise an error.

## The silent bug

Subtracting predictions of shape (n, 1) from targets of shape (n,) broadcasts to (n, n).

```python
predictions, targets = np.array([[1.0], [2.0], [3.0]]), np.array([1.0, 2.0, 3.0])
print((predictions - targets).shape, round(float(((predictions - targets) ** 2).mean()), 3))
print((predictions[:, 0] - targets).shape, float(((predictions[:, 0] - targets) ** 2).mean()))
```

```output
(3, 3) 1.333
(3,) 0.0
```

The predictions are perfect, yet the first loss is not zero. Check shapes.

## Einsum

Letters that appear in the inputs but not the output are summed over.

| Expression | Meaning |
| --- | --- |
| `i,i->` | dot product |
| `ij,jk->ik` | matrix product |
| `ij->ji` | transpose |
| `bqd,bkd->bqk` | for each batch, every query with every key |

```python
rng = np.random.default_rng(0)
Q, K = rng.normal(size=(2, 5, 8)), rng.normal(size=(2, 7, 8))
scores = np.einsum("bqd,bkd->bqk", Q, K)
print(scores.shape, np.allclose(scores, Q @ K.transpose(0, 2, 1)))
```

```output
(2, 5, 7) True
```

That last line is the score table at the centre of attention.

## Practise

<details><summary>What shape is (8, 1, 6) + (7, 1)?</summary>
(8, 7, 6).
</details>

## Key terms

* **Broadcasting:** implicit expansion of length-1 axes.
* **Einsum:** notation that names axes and sums the ones left out.
