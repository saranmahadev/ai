A **linear combination** adds scaled copies of some vectors. Their **span** is everything that can be reached this way. It tells you what a set of building blocks can and cannot express.

**You need:** [[Vector Operations]].

## Mixing

c₁v₁ + c₂v₂, with any numbers c₁ and c₂, negative ones included.

| Vectors | Span |
| --- | --- |
| one non-zero vector | a line through the origin |
| two that point along different lines | the whole plane |
| two on the same line | still only that line |
| two independent vectors in 3D | a plane |

The zero vector is always in the span: take every amount to be zero.

## Mixing paint

With two paints you can make every blend of them and nothing else. A third colour helps only if it cannot already be mixed from the first two. Span is the set of colours you can reach.

## Can we reach the target?

Asking whether t lies in the span of v₁ and v₂ is asking for amounts that make it. That is a system of equations.

```python
import numpy as np
v1, v2, target = np.array([1, 0]), np.array([1, 1]), np.array([5, 4])

V = np.column_stack([v1, v2])
amounts = np.linalg.solve(V, target)
print(amounts, V @ amounts)
```

```output
[1. 4.] [5. 4.]
```

Now use two vectors on one line.

```python
V = np.column_stack([[1, 2], [2, 4]])
best, *_ = np.linalg.lstsq(V, target, rcond=None)
print(np.round(V @ best, 2), "target was", target)
```

```output
[2.6 5.2] target was [5 4]
```

The closest reachable point is not the target: the span is just a line. Finding that closest point is [[Least Squares]].

## Why it matters

A linear model's predictions for a data set are a linear combination of its feature columns. If the truth does not lie near their span, no choice of weights will fit. Adding a new, different feature widens the span.

## Practise

<details><summary>Is (7, 7) in the span of (1, 1)?</summary>
Yes: seven of it.
</details>

<details><summary>Can two vectors span three-dimensional space?</summary>
No. At most a plane.
</details>

## Key terms

* **Linear combination:** a sum of scaled vectors.
* **Span:** all linear combinations of a set of vectors.
