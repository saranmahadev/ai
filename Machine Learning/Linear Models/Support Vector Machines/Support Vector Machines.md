Among all lines that separate two classes, a **support vector machine** picks the one with the widest empty street around it.

**You need:** [[The Perceptron]], [[Ridge and Lasso]] and [[Orthogonality and Projection]].

## The margin

![Two groups of points separated by a line with a street around it; the points on the street's edges are the support vectors.](_figures/margin.svg)

The distance of x from the boundary w·x + b = 0 is |w·x + b|/‖w‖. Scale w so that the nearest points give ±1; the street is then 2/‖w‖ wide. Widest street means:

$$\min \tfrac12\|w\|^2 \quad\text{subject to}\quad y_i(w\cdot x_i + b) \ge 1$$

## Why the widest street

A line that only just separates the training points will misplace new ones that fall a little differently. A wide margin leaves room for that.

## Allowing violations

Real classes overlap. The **soft margin** (Cortes and Vapnik, 1995) charges for each violation, with C setting the price:

$$\min \tfrac12\|w\|^2 + C\sum_i \max\big(0,\; 1 - y_i(w\cdot x_i + b)\big)$$

The second term is the **hinge loss**: zero for points safely beyond the street.

## Train it by descent

```python
import numpy as np
rng = np.random.default_rng(0)
X = np.vstack([rng.normal([-1.5, -1.5], 1, (50, 2)), rng.normal([1.5, 1.5], 1, (50, 2))])
y = np.r_[-np.ones(50), np.ones(50)]

def svm(C, steps=20000):
    w, b = np.zeros(2), 0.0
    for t in range(1, steps + 1):
        inside = y * (X @ w + b) < 1
        gw = w - C * (y[inside] @ X[inside])
        gb = -C * y[inside].sum()
        rate = 1 / (100 + t)
        w, b = w - rate * gw, b - rate * gb
    return w, b

for C in (0.01, 1, 100):
    w, b = svm(C)
    m = y * (X @ w + b)
    print(f"C={C:<6} street {2 / np.linalg.norm(w):5.2f}  on or inside {np.sum(m <= 1.02):3}  accuracy {np.mean(m > 0):.2f}")
```

```output
C=0.01   street  3.90  on or inside  49  accuracy 0.96
C=1      street  1.32  on or inside  10  accuracy 0.97
C=100    street  1.18  on or inside   8  accuracy 0.97
```

Small C gives a wide, relaxed street; large C a narrow, strict one.

```bench
id: margin-maximiser
title: The widest street
fallback: Change the strictness C and watch the margin and support vectors.
```

Why only a few points matter, and how this leads to curved boundaries: [[The SVM Dual]].

## Using them

Scale features first. SVMs output a score, not a probability. They remain strong on small and medium datasets; kernel versions scale poorly beyond tens of thousands of examples.

## Practise

<details><summary>Delete a point far outside the street. What happens?</summary>
Nothing: it has zero hinge loss and does not affect the solution.
</details>

## Key terms

* **Margin:** the half-width of the street.
* **Support vector:** a point on or inside it.
