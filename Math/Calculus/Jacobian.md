When a function has several inputs **and** several outputs, its derivative is a matrix: the **Jacobian**. Entry (i, j) is how output i changes with input j. It is the linear map that best imitates the function near a point.

**You need:** [[Partial Derivatives]], [[Gradients]] and [[Matrices as Transformations]].

## One row per output

J has a row for each output (that output's gradient) and a column for each input. For f: ℝⁿ → ℝᵐ it is m × n, and

f(x + Δ) ≈ f(x) + J Δ

```python
import numpy as np
f = lambda p: np.array([p[0] ** 2 * p[1], 5 * p[0] + np.sin(p[1])])
J = lambda p: np.array([[2 * p[0] * p[1], p[0] ** 2], [5, np.cos(p[1])]])

p, step = np.array([1.0, 2.0]), np.array([0.01, -0.02])
print(np.round(J(p), 4))
print(np.round(f(p + step), 4), np.round(f(p) + J(p) @ step, 4))
```

```output
[[ 4.      1.    ]
 [ 5.     -0.4161]]
[2.0198 5.9674] [2.02   5.9676]
```

## A table of sensitivities

Read row i as "what output i listens to" and column j as "what input j affects". A diagonal Jacobian means each output depends only on its own input, which is why element-wise functions are cheap.

## Chains become matrix products

The Jacobian of g(f(x)) is J_g J_f, the chain rule with matrices.

## Common Jacobians

| Function | Jacobian |
| --- | --- |
| Wx + b | W |
| element-wise, such as ReLU | diagonal |
| softmax | diag(p) − ppᵀ |

```python
def softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()

z = np.array([2.0, 1.0, 0.0])
p = softmax(z)
analytic = np.diag(p) - np.outer(p, p)
numeric = np.column_stack([(softmax(z + 1e-6 * e) - softmax(z - 1e-6 * e)) / 2e-6 for e in np.eye(3)])
print(np.round(analytic, 4))
print(np.allclose(analytic, numeric))
```

```output
[[ 0.2227 -0.1628 -0.0599]
 [-0.1628  0.1848 -0.022 ]
 [-0.0599 -0.022   0.0819]]
True
```

Every column adds to zero: the probabilities must still total 1.

## Never build it if you can avoid it

For a layer from 4,096 to 4,096 values the Jacobian has nearly 17 million entries. Backpropagation only needs its product with a vector, vᵀJ, which can be computed directly. For element-wise functions that is one multiplication per entry.

## Practise

<details><summary>What shape is the Jacobian of a function from 10 numbers to 3?</summary>
3 × 10.
</details>

## Key terms

* **Jacobian:** the matrix of all first partial derivatives.
* **Vector-Jacobian product:** what backpropagation computes.
