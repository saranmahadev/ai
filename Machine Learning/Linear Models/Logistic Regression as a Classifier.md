Logistic regression outputs a probability. Turning it into a decision needs a **threshold**, and the threshold decides which mistakes you make.

**You need:** [[Linear Regression in Practice]], [[Logistic Regression and the Sigmoid]] and [[Cross-Entropy]].

## Why not squared error here

A confident wrong answer, saying 0.99 when the truth is 0, should cost a great deal. Squared error charges it at most 1; cross-entropy charges more and more without limit.

## Why this loss

Each label is a coin flip with probability p = σ(w·x). The likelihood of the data is ∏ pʸ(1 − p)¹⁻ʸ; its negative logarithm is the **cross-entropy**. Differentiating:

$$\nabla L = X^{\mathsf T}(p - y)$$

There is no closed-form solution, but the loss is convex, so there is one valley to descend.

## Newton's method converges fast

The second derivative is XᵀSX, with S = diag(p(1 − p)).

```python
import numpy as np
rng = np.random.default_rng(0)
n = 400
x = rng.normal(0, 1, (n, 2))
X = np.column_stack([np.ones(n), x])
p_true = 1 / (1 + np.exp(-(X @ np.array([-0.5, 2.0, -1.0]))))
y = (rng.random(n) < p_true).astype(float)

w = np.zeros(3)
for step in range(1, 9):
    p = 1 / (1 + np.exp(-X @ w))
    H = X.T @ (X * (p * (1 - p))[:, None])
    move = np.linalg.solve(H, X.T @ (p - y))
    w -= move
    print(f"step {step}  w {np.round(w, 3)}  size of step {np.linalg.norm(move):.6f}")
    if np.linalg.norm(move) < 1e-6:
        break
```

```output
step 1  w [-0.23   1.151 -0.433]  size of step 1.250679
step 2  w [-0.365  1.754 -0.68 ]  size of step 0.665538
step 3  w [-0.425  2.01  -0.797]  size of step 0.288335
step 4  w [-0.434  2.046 -0.815]  size of step 0.040847
step 5  w [-0.434  2.047 -0.815]  size of step 0.000693
step 6  w [-0.434  2.047 -0.815]  size of step 0.000000
```

## Reading the weights

A weight adds to the **log-odds**: raising x₁ by one multiplies the odds by e^w₁.

```python
print(np.round(np.exp(w[1:]), 2))
```

```output
[7.74 0.44]
```

## The threshold

```python
p = 1 / (1 + np.exp(-X @ w))
for t in (0.2, 0.5, 0.8):
    pred = p >= t
    tp, fp, fn = np.sum(pred & (y == 1)), np.sum(pred & (y == 0)), np.sum(~pred & (y == 1))
    print(f"threshold {t}: precision {tp / (tp + fp):.2f}  recall {tp / (tp + fn):.2f}  false alarms {fp:3}  misses {fn:3}")
```

```output
threshold 0.2: precision 0.61  recall 0.94  false alarms 101  misses  10
threshold 0.5: precision 0.78  recall 0.74  false alarms  35  misses  44
threshold 0.8: precision 0.87  recall 0.42  false alarms  11  misses  97
```

```bench
id: logistic-threshold
title: Move the threshold
fallback: Slide the decision threshold and watch false alarms and misses trade places.
```

## Reading the thresholds

At 0.2 the model catches 94% of positives and raises 101 false alarms. At 0.8 it raises only 11 but misses 97. The model is the same in every row; only the decision rule moved.

## Is the probability right?

Among cases given 0.7, about 70% should be positive. Logistic regression is usually reasonably calibrated when the model fits; heavy regularisation or resampling distorts it.

## Practise

<details><summary>A cancer screen: low or high threshold?</summary>
Low: a miss costs far more than a false alarm.
</details>

## Key terms

* **Log-odds:** ln(p/(1−p)), linear in the features.
