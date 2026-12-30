Where the gradient is zero the surface is flat. That spot may be a **minimum**, a **maximum** or a **saddle**, and curvature tells which.

**You need:** [[Derivatives]], [[Higher Derivatives and Curvature]] and [[Hessian]].

## Local and global

A **local** minimum is lowest in its neighbourhood; the **global** minimum is lowest anywhere. Gradient methods see only the neighbourhood.

## Classify with the Hessian

All eigenvalues positive: minimum. All negative: maximum. Mixed signs: saddle.

```python
import numpy as np
f = lambda x, y: x ** 4 / 4 - x ** 2 / 2 + y ** 2 / 2

for x in (-1.0, 0.0, 1.0):                      # gradient is (x^3 - x, y): zero at these points
    H = np.array([[3 * x ** 2 - 1, 0], [0, 1.0]])
    values = np.linalg.eigvalsh(H)
    kind = "minimum" if values.min() > 0 else "saddle" if values.max() > 0 else "maximum"
    print((x, 0.0), f(x, 0), values, kind)
```

```output
(-1.0, 0.0) -0.25 [1. 2.] minimum
(0.0, 0.0) 0.0 [-1.  1.] saddle
(1.0, 0.0) -0.25 [1. 2.] minimum
```

## Reading the classification

The function has two minima at x = ±1 with value −0.25 and a saddle between them at the origin. The descent listed below starts near the saddle and takes about ninety steps to leave.

## Why saddles matter

With thousands of directions, a flat point is a minimum only if every one curves upward. Saddles are far more common, and near them gradients are tiny, so training can seem stuck.

```python
p = np.array([1e-4, 1.0])                       # near the saddle of x^4/4 - x^2/2 + y^2/2
for step in range(1, 121):
    x, y = p
    p = p - 0.1 * np.array([x ** 3 - x, y])
    if step % 30 == 0:
        print(step, np.round(p, 4), round(float(f(*p)), 4))
```

```output
30 [0.0017 0.0424] 0.0009
60 [0.0304 0.0018] -0.0005
90 [4.756e-01 1.000e-04] -0.1003
120 [0.9973 0.    ] -0.25
```

The loss sits near zero for a long while, then drops. A plateau is not proof of having finished.

## Practise

<details><summary>Is every zero-gradient point an optimum?</summary>
No: saddles and flat stretches also have zero gradient.
</details>

## Key terms

* **Critical point:** where the gradient is zero.
* **Saddle point:** up in some directions, down in others.
