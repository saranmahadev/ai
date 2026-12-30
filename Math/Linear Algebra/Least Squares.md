With more equations than unknowns there is usually no exact solution. **Least squares** chooses the unknowns that make the sum of squared errors as small as possible. It is linear regression.

**You need:** [[Solving Linear Systems]], [[Transpose, Identity and Inverse]] and [[Orthogonality and Projection]].

## Set-up

Fit y = c + mx to (1, 1), (2, 2), (3, 2). Each point gives a row (1, x) of A and an entry of b. No (c, m) satisfies all three.

## Why not make the errors add to zero

Errors of +5 and −5 cancel, so many bad lines have a total error of zero. Squaring makes every miss count and punishes big ones more, and it leads to equations that can be solved exactly.

## Derivation

Ax ranges over the span of A's columns. The point of that span closest to b is the **projection** of b, and then the residual r = b − Ax is orthogonal to every column:

Aᵀ(b − Ax) = 0, so **AᵀAx = Aᵀb**

These are the **normal equations**.

```python
import numpy as np
x = np.array([1.0, 2.0, 3.0])
b = np.array([1.0, 2.0, 2.0])
A = np.column_stack([np.ones_like(x), x])

c, m = np.linalg.solve(A.T @ A, A.T @ b)
r = b - A @ [c, m]
print(f"c = {c:.4f}, m = {m:.4f}")
print(np.round(r, 4), np.round(A.T @ r, 10) + 0)
```

```output
c = 0.6667, m = 0.5000
[-0.1667  0.3333 -0.1667] [0. 0.]
```

The residuals are orthogonal to both columns; against the column of ones, that means they add to zero.

## Move the line

```bench
id: least-squares-fit
title: The line with the smallest squared error
fallback: A slider tilts a line away from the best slope and the bench shows the squares on the residuals and their total.
```

**Try this**

1. Set the tilt to zero and note the total.
2. Tilt either way. Does the total ever fall below it?

## Use a stable solver

Forming AᵀA squares the condition number. Libraries solve least squares by other factorisations.

```python
fit, *_ = np.linalg.lstsq(A, b, rcond=None)
print(np.round(fit, 4))
print(round(float(np.linalg.cond(A)), 1), round(float(np.linalg.cond(A.T @ A)), 1))
```

```output
[0.6667 0.5   ]
6.8 46.1
```

## Curves too

"Linear" refers to the unknowns. Add a column x² and the same method fits a parabola.

```python
x = np.array([-2.0, -1, 0, 1, 2])
y = np.array([4.1, 0.9, 0.2, 1.1, 3.9])
A = np.column_stack([np.ones_like(x), x, x ** 2])
print(np.round(np.linalg.lstsq(A, y, rcond=None)[0], 3))
```

```output
[ 0.097 -0.02   0.971]
```

## When to distrust it

Squared error gives a single outlier great influence, and nearly dependent columns make the weights unstable. Adding λ‖x‖² (**ridge regression**) solves (AᵀA + λI)x = Aᵀb, which steadies them.

## Practise

<details><summary>What is the least-squares fit of a single constant to 2, 4 and 9?</summary>
Their mean, 5.
</details>

## Key terms

* **Residual:** target minus prediction.
* **Normal equations:** AᵀAx = Aᵀb.
* **Ridge regression:** least squares with a penalty on the size of the weights.
