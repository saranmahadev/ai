For a yes/no question, take a weighted sum as in linear regression and pass it through the **sigmoid** to get a probability.

**You need:** [[Functions AI Loves]], [[Cross-Entropy]], [[Derivatives of Exp, Log and Sigmoid]] and [[Linear Regression End to End]].

## The model

$$z = Xw + b, \qquad p = \sigma(z) = \frac{1}{1+e^{-z}}$$

Predicting "yes" when p ≥ 0.5 is the same as z ≥ 0, so the **decision boundary** w·x + b = 0 is a line or a flat plane.

## Why squash the score

A weighted sum can be any number, and a probability cannot. The sigmoid maps large positive scores near 1, large negative ones near 0 and zero to one half.

## Loss and gradient

$$L = -\frac1n\sum\big[y\ln p + (1-y)\ln(1-p)\big], \qquad \nabla_w L = \frac1n X^{\mathsf T}(p-y)$$

The sigmoid's slope cancels against the logarithm's, leaving prediction minus truth.

## One example at a time

With w = 1 and b = −3:

```python
import numpy as np
sigmoid = lambda z: 1 / (1 + np.exp(-z))
for x in (1.0, 3.0, 5.0):
    p = sigmoid(x - 3)
    print(x, round(float(p), 4), " loss if yes", round(float(-np.log(p)), 3), " if no", round(float(-np.log(1 - p)), 3))
```

```output
1.0 0.1192  loss if yes 2.127  if no 0.127
3.0 0.5  loss if yes 0.693  if no 0.693
5.0 0.8808  loss if yes 0.127  if no 2.127
```

## Train it

```python
rng = np.random.default_rng(0)
X = np.vstack([rng.normal([-1, -1], 1, (100, 2)), rng.normal([1, 1], 1, (100, 2))])
y = np.r_[np.zeros(100), np.ones(100)]
w, b = np.zeros(2), 0.0
for step in range(1, 501):
    p = sigmoid(X @ w + b)
    w -= 0.5 * X.T @ (p - y) / len(y)
    b -= 0.5 * np.mean(p - y)
    if step in (1, 10, 100, 500):
        loss = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))
        print(f"step {step:3}  loss {loss:.4f}  accuracy {np.mean((p >= 0.5) == y):.3f}")
print(np.round(w, 2), round(float(b), 2))
```

```output
step   1  loss 0.6931  accuracy 0.500
step  10  loss 0.2812  accuracy 0.885
step 100  loss 0.2266  accuracy 0.895
step 500  loss 0.2261  accuracy 0.895
[1.94 1.72] 0.08
```

The first loss is ln 2: with zero weights every probability is one half.

```bench
id: boundary-drawer
title: Draw the decision boundary
fallback: Move the boundary and sharpness of a sigmoid classifier and watch accuracy and log loss.
```

**Try this**

1. Place the boundary between the groups by hand.
2. Make the curve very steep with the boundary in the wrong place.

## Limits

A linear boundary cannot separate XOR-like patterns ([[A Neural Network from Scratch]] can). And if the classes separate perfectly, the best weights run off to infinity, which regularisation prevents.

## Practise

<details><summary>With w = 2 and b = −4, where is the boundary?</summary>
x = 2.
</details>

## Key terms

* **Logit:** the score z before the sigmoid.
* **Decision boundary:** where the probability is one half.
