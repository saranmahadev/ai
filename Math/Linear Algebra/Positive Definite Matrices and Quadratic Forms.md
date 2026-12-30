The expression xᵀAx turns a vector into a number and draws a surface: a **bowl**, a hill or a saddle. A symmetric matrix whose surface is a bowl is **positive definite**. It is what makes a lowest point exist and be unique.

**You need:** [[Eigenvalues and Eigenvectors]] and [[Least Squares]].

## Three shapes

For two variables, xᵀAx = ax² + 2bxy + cy².

![Contour lines of three quadratic forms: ellipses for a bowl, long thin ellipses for a narrow bowl, and crossing hyperbola curves for a saddle.](_figures/quadratic-forms.svg)

| Eigenvalues | Name | Shape at the origin |
| --- | --- | --- |
| all positive | positive definite | bowl: a minimum |
| all zero or positive | positive semidefinite | trough with flat directions |
| all negative | negative definite | hill: a maximum |
| mixed signs | indefinite | saddle |

The reason: in the basis of eigenvectors the form is λ₁u₁² + λ₂u₂² + …, a sum of squares weighted by the eigenvalues.

```python
import numpy as np
for name, A in [("bowl", [[2, 1], [1, 2]]), ("trough", [[1, 1], [1, 1]]), ("saddle", [[1, 0], [0, -1]])]:
    values = np.linalg.eigvalsh(A)
    print(f"{name:7}", values + 0)
```

```output
bowl    [1. 3.]
trough  [0. 2.]
saddle  [-1.  1.]
```

## Reading the eigenvalues

(1, 3): curving up both ways, a bowl. (0, 2): flat along one direction, a trough with a whole line of lowest points. (−1, 1): up one way and down the other, a saddle with no lowest point.

## Where they come from

AᵀA is always positive semidefinite, because xᵀAᵀAx = ‖Ax‖², a squared length. It is positive definite when A's columns are independent, which is exactly when least squares has one answer. **Covariance matrices** are of this form too.

## Curvature and training

Near a minimum, a smooth loss looks like ½xᵀHx, where H is the matrix of second derivatives. Its eigenvalues are the curvature in each direction, and their ratio decides how hard gradient descent has to work.

```python
def descend(curvatures, rate, steps):
    x = np.ones(2)
    for _ in range(steps):
        x = x - rate * np.array(curvatures) * x
    return float(np.abs(x).max())

for curvatures in ([1, 1], [1, 10], [1, 100]):
    rate = 1 / max(curvatures)
    print(curvatures, f"{descend(curvatures, rate, 50):.3f}")
```

```output
[1, 1] 0.000
[1, 10] 0.005
[1, 100] 0.605
```

The step size is limited by the steepest direction, so the flat one crawls. This is one reason for momentum and adaptive optimisers.

## Practise

<details><summary>Is [[3, 0], [0, 0]] positive definite?</summary>
No, semidefinite: the form is 3x², flat along y.
</details>

## Key terms

* **Quadratic form:** xᵀAx.
* **Positive definite:** xᵀAx above zero for every non-zero x.
* **Saddle:** up in some directions, down in others.
