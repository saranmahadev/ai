The **Hessian** is the matrix of all second partial derivatives. It describes curvature in every direction, and so tells a minimum from a maximum or a saddle, and how hard a surface is to descend.

**You need:** [[Higher Derivatives and Curvature]], [[Partial Derivatives]] and [[Eigenvalues and Eigenvectors]].

## The matrix

H(i, j) = ∂²f/∂xᵢ∂xⱼ. For smooth functions it is symmetric. Near a point,

f(x + Δ) ≈ f(x) + ∇f · Δ + ½ Δᵀ H Δ

At a flat point the gradient term is zero, so the quadratic form decides.

| Eigenvalues of H | The flat point is a |
| --- | --- |
| all positive | local minimum |
| all negative | local maximum |
| mixed | saddle |
| some zero, none mixed | undecided |

```python
import numpy as np
cases = {"x^2 + y^2": [[2, 0], [0, 2]], "-x^2 - y^2": [[-2, 0], [0, -2]],
         "x^2 - y^2": [[2, 0], [0, -2]], "x^2 + 4xy + y^2": [[2, 4], [4, 2]]}
for name, H in cases.items():
    values = np.linalg.eigvalsh(H)
    kind = "minimum" if values.min() > 0 else "maximum" if values.max() < 0 else "saddle"
    print(f"{name:17}{values}  {kind}")
```

```output
x^2 + y^2        [2. 2.]  minimum
-x^2 - y^2       [-2. -2.]  maximum
x^2 - y^2        [-2.  2.]  saddle
x^2 + 4xy + y^2  [-2.  6.]  saddle
```

The last one has positive second derivatives along both axes and is still a saddle. You must look at all directions.

## The saddle picture

On a mountain pass you are at a low point along the ridge and a high point along the road. The ground is flat under your feet, yet you are at neither a peak nor a valley.

## Saddles in high dimensions

With many variables, a flat point needs every one of thousands of eigenvalues to be positive to be a minimum. Saddles are far more common than poor minima.

## Condition number

The ratio of the largest to the smallest eigenvalue says how stretched the bowl is, and so how slowly gradient descent will travel along it.

## Size

A model with n parameters has an n × n Hessian. For a million parameters that is 10¹² numbers. Practical methods use only its products with vectors, or cheap estimates of its diagonal.

## Practise

<details><summary>What is the Hessian of 3x² + 2xy + y²?</summary>
[[6, 2], [2, 2]], and it is positive definite.
</details>

## Key terms

* **Hessian:** the matrix of second partial derivatives.
* **Saddle point:** flat, but up one way and down another.
