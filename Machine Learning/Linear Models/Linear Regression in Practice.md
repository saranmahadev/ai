**Linear regression** predicts a number as a weighted sum of features. It is the first model to try, and a strict one to beat. Using it well means knowing what its numbers mean and when they mislead.

**You need:** [[Least Squares]], [[Feature Engineering]] and [[The Learning Loop]].

## A price tag for each feature

A linear model says the price is a starting amount, plus so much per square metre, plus or minus so much per year of age. Training finds the amounts that make the total miss as little as possible.

## Where the solution comes from

Put a column of ones in X for the intercept. The loss is L(w) = ‖Xw − y‖². Its gradient is 2Xᵀ(Xw − y). Setting it to zero gives the **normal equations**:

$$X^{\mathsf T}X\,w = X^{\mathsf T}y$$

So the residuals are at right angles to every column: nothing left in them can be explained linearly by the features.

**Why squares?** If y = Xw plus Gaussian noise, the most probable weights are exactly the least-squares ones ([[Maximum Likelihood]]).

## Fit and inspect

```python
import numpy as np
rng = np.random.default_rng(0)
n = 200
area = rng.uniform(40, 150, n)
age = rng.uniform(0, 50, n)
price = 30 + 2.0 * area - 0.8 * age + rng.normal(0, 15, n)
X = np.column_stack([np.ones(n), area, age])
w = np.linalg.lstsq(X, price, rcond=None)[0]
r = price - X @ w
print("weights", np.round(w, 2))
print("residuals at right angles to the columns:", np.allclose(X.T @ r, 0))
print("RMSE", round(float(np.sqrt(np.mean(r ** 2))), 1), " R²", round(float(1 - (r ** 2).sum() / ((price - price.mean()) ** 2).sum()), 3))
```

```output
weights [29.29  2.   -0.73]
residuals at right angles to the columns: True
RMSE 14.8  R² 0.954
```

Read a weight as: change in price per unit of that feature, **with the others held fixed**. It is not a causal statement.

## Residuals tell what is missing

Fit a line to curved data: the numbers look fine, the residuals show the curve.

```python
x = np.linspace(0, 10, 100)
y = 0.3 * x ** 2 + rng.normal(0, 1, 100)
A = np.column_stack([np.ones(100), x])
res = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]
print("average residual: left", res[:33].mean().round(1), " middle", res[33:66].mean().round(1), " right", res[66:].mean().round(1))
```

```output
average residual: left 1.2  middle -2.3  right 1.0
```

## One point can rule

```bench
id: regression-diagnostics
title: Lines, residuals and outliers
fallback: Move points and watch the fitted line, residuals and R squared respond.
```

Squared error lets a single distant point swing the line. Inspect it; if it is real, consider a loss that grows more slowly, such as absolute error or Huber's.

## Correlated features

When two features nearly duplicate each other, their sum is well determined and their split is not.

```python
a = rng.normal(size=100)
b = a + rng.normal(0, 0.01, 100)
t = a + b + rng.normal(0, 0.5, 100)
for seed_rows in (slice(0, 50), slice(50, 100)):
    A = np.column_stack([a[seed_rows], b[seed_rows]])
    w = np.linalg.lstsq(A, t[seed_rows], rcond=None)[0]
    print("weights", np.round(w, 1), " sum", round(float(w.sum()), 2))
```

```output
weights [ 3.7 -1.7]  sum 1.94
weights [ 9.8 -7.8]  sum 2.03
```

[[Ridge and Lasso]] tames this.

## Reading the two fits

Both runs give a sum near 2, yet the separate weights are 3.7 and −1.7 in one and 9.8 and −7.8 in the other. Predictions barely differ. Do not read a meaning into a single weight when features move together.

## Practise

<details><summary>What does R² = 0 mean?</summary>
The model does no better than always predicting the mean.
</details>

## Key terms

* **Normal equations:** the conditions for the least-squares weights.
* **Residual:** observed minus predicted.
