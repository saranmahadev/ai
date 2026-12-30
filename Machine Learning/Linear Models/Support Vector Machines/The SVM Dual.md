The SVM can be rewritten so that the data appear only as dot products, and so that most examples drop out. Both facts matter.

**You need:** [[Support Vector Machines]] and [[Constraints and Lagrange Multipliers]].

## Lagrange multipliers

Give each constraint a price αᵢ ≥ 0. Setting the derivatives in w and b to zero gives

$$w = \sum_i \alpha_i y_i x_i, \qquad \sum_i \alpha_i y_i = 0$$

Substituting back leaves a problem in α alone:

$$\max_\alpha \sum_i \alpha_i - \tfrac12\sum_{i,j}\alpha_i\alpha_j y_i y_j\,(x_i\cdot x_j), \qquad 0 \le \alpha_i \le C$$

## What the conditions say

| αᵢ | The point is |
| --- | --- |
| 0 | safely outside the street, and irrelevant |
| between 0 and C | exactly on an edge |
| C | inside the street or misclassified |

## Posts that hold the fence

Only points touching the street or breaking into it have weight. Delete a point far outside, retrain, and the line does not move.

## Solve a small one

Changing two multipliers at a time keeps Σαy = 0 (the idea of Platt's SMO, 1998).

```python
import numpy as np
X = np.array([[1.0, 1], [2, 2.5], [0, 2], [4, 3], [5, 5], [6, 2]])
y = np.array([-1.0, -1, -1, 1, 1, 1])
K = X @ X.T
C, a = 10.0, np.zeros(6)

for sweep in range(2000):
    for i in range(6):
        for j in range(i + 1, 6):
            g = 1 - (K * np.outer(y, y)) @ a
            curve = K[i, i] + K[j, j] - 2 * K[i, j]
            t = (y[i] * g[i] - y[j] * g[j]) / curve
            lo_i, hi_i = sorted((-a[i] * y[i], (C - a[i]) * y[i]))
            lo_j, hi_j = sorted((a[j] * y[j], -(C - a[j]) * y[j]))
            t = min(max(t, lo_i, lo_j), hi_i, hi_j)
            a[i] += y[i] * t
            a[j] -= y[j] * t

w = (a * y) @ X
on_edge = (a > 1e-6) & (a < C - 1e-6)
b = np.mean(y[on_edge] - X[on_edge] @ w)
print("alpha", np.round(a, 3))
print("w", np.round(w, 3), " b", round(float(b), 3))
print("y(w·x + b)", np.round(y * (X @ w + b), 2))
```

```output
alpha [0.    0.471 0.    0.471 0.    0.   ]
w [0.941 0.235]  b -3.471
y(w·x + b) [2.29 1.   3.   1.   2.41 2.65]
```

Only the points with α > 0 define the line, and they sit at exactly 1.

## The door to kernels

Training and prediction use only x·x′. Replace it with another similarity k(x, x′) and the line is drawn in a different, perhaps vastly larger, space: [[Kernel Methods]].

## Practise

<details><summary>Which points are needed to make a prediction?</summary>
Only the support vectors.
</details>

## Key terms

* **Dual problem:** the equivalent problem in the multipliers.
