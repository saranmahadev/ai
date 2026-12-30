**Linear regression** predicts a number with a straight line or flat plane. It is the smallest complete example of learning: a model, a loss, a gradient and an update.

**You need:** [[Linear Functions]], [[Loss Functions]], [[Least Squares]] and [[Gradient Descent]].

## In matrix form

Stack n examples as the rows of X, with a column of ones for the intercept.

| Piece | Formula | Shape |
| --- | --- | --- |
| prediction | ŷ = Xw | (n) |
| loss | (1/n)‖Xw − y‖² | a number |
| gradient | (2/n)Xᵀ(Xw − y) | (d) |
| exact answer | solve XᵀXw = Xᵀy | (d) |

## The data

```python
import numpy as np
x = np.array([1.0, 2, 3, 4, 5])
y = np.array([2.0, 3, 5, 4, 6])
X = np.column_stack([x, np.ones_like(x)])
print(X.shape)
```

```output
(5, 2)
```

## What the four pieces are

The model is the line, the loss is the average squared miss, the gradient says how the miss changes if the slope or intercept moves, and the update moves them. Every later network has the same four parts.

## Solve it exactly

```python
w = np.linalg.lstsq(X, y, rcond=None)[0]
residual = y - X @ w
print("slope and intercept", np.round(w, 3))
print("residuals", np.round(residual, 3))
r2 = 1 - np.sum(residual ** 2) / np.sum((y - y.mean()) ** 2)
print("MSE", round(float(np.mean(residual ** 2)), 3), " R²", round(float(r2), 3))
```

```output
slope and intercept [0.9 1.3]
residuals [-0.2 -0.1  1.  -0.9  0.2]
MSE 0.38  R² 0.81
```

R² is the share of the variation in y that the line accounts for.

## Or walk there

```python
w = np.zeros(2)
for step in range(1, 1001):
    w -= 0.01 * (2 / len(y)) * X.T @ (X @ w - y)
    if step in (1, 2, 3, 100, 1000):
        print(f"step {step:4}  w {np.round(w, 3)}  MSE {np.mean((X @ w - y) ** 2):.3f}")
```

```output
step    1  w [0.276 0.08 ]  MSE 10.719
step    2  w [0.486 0.142]  MSE 6.476
step    3  w [0.647 0.19 ]  MSE 4.003
step  100  w [1.093 0.604]  MSE 0.468
step 1000  w [0.909 1.267]  MSE 0.380
```

The loss is close to its minimum long before the two weights are: the intercept moves slowly because the two columns have very different sizes ([[Conditioning]]).

```bench
id: regression-workshop
title: Fit a line by hand, by formula and by descent
fallback: Drag points and adjust slope and intercept, or run gradient descent, and compare with the best-fit line.
```

**Try this**

1. Fit by hand, then compare with the closed form.
2. Raise the learning rate until descent breaks.
3. Drag one point far away.

## Check on new data

A good fit to the training points says nothing certain about others, and predictions far outside the data's range deserve no trust.

## Practise

<details><summary>What does the model predict at x = 6?</summary>
0.9 × 6 + 1.3 = 6.7.
</details>

## Key terms

* **Design matrix:** the examples stacked as rows.
* **Residual:** truth minus prediction.
