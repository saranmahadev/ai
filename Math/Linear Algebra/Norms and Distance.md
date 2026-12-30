A **norm** measures the size of a vector, and the distance between two vectors is the norm of their difference. Different norms answer "how big?" differently, and a model trained under one behaves differently from a model trained under another.

**You need:** [[Scalars and Vectors]], [[Vector Operations]] and [[Coordinates and Distance]].

## Three common norms

| Norm | Formula | (3, 4) |
| --- | --- | --- |
| L1 | sum of absolute values | 7 |
| L2 | square root of the sum of squares | 5 |
| L∞ | largest absolute value | 4 |

![The sets of points of size 1 under three norms: a diamond for L1, a circle for L2 and a square for L-infinity.](_figures/unit-balls.svg)

```python
import numpy as np
v = np.array([3, -4])
for order in (1, 2, np.inf):
    print(order, float(np.linalg.norm(v, order)))
unit = v / np.linalg.norm(v)
print(unit, float(np.linalg.norm(unit)))
```

```output
1 7.0
2 5.0
inf 4.0
[ 0.6 -0.8] 1.0
```

A norm is zero only for the zero vector, scales with the vector, and obeys the **triangle inequality**: ‖a + b‖ ≤ ‖a‖ + ‖b‖.

## Three travellers

From home to a point 3 blocks east and 4 north: a bird flies 5 (L2), a taxi drives 7 (L1), and a chess king, moving diagonally when it can, needs 4 steps (L∞).

## Which error to minimise

Squared error (L2) punishes a large miss heavily; absolute error (L1) counts every unit the same. The best single guess differs.

```python
data = np.array([2, 3, 3, 4, 40])          # one wild value
guesses = np.arange(0, 401) / 10
squared = [((data - g) ** 2).sum() for g in guesses]
absolute = [np.abs(data - g).sum() for g in guesses]
print("best under squared error: ", float(guesses[np.argmin(squared)]), "mean  ", float(data.mean()))
print("best under absolute error:", float(guesses[np.argmin(absolute)]), "median", float(np.median(data)))
```

```output
best under squared error:  10.4 mean   10.4
best under absolute error: 3.0 median 3.0
```

Squared error gives the **mean**, which the wild value drags upward. Absolute error gives the **median**, which hardly notices it.

## As a penalty

Adding λ‖w‖ to a model's error keeps weights small. With L2 all weights shrink. With L1 many become exactly zero, because the diamond has corners on the axes and solutions tend to land on them. The Machine Learning course builds on this.

## Practise

<details><summary>Which of L1, L2 and L∞ is largest for (1, 1, 1, 1)?</summary>
L1 = 4, L2 = 2, L∞ = 1.
</details>

## Key terms

* **Norm:** a measure of a vector's size.
* **Unit ball:** all vectors of norm at most 1.
