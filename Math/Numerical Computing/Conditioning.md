Some problems amplify tiny changes in the input into large changes in the answer, **whatever algorithm** you use. The **condition number** measures that.

**You need:** [[Solving Linear Systems]], [[Eigenvalues and Eigenvectors]] and [[Floating Point]].

## Two nearly parallel lines

```python
import numpy as np
A = np.array([[1.0, 1.0], [1.0, 1.001]])
for b in ([2.0, 2.001], [2.0, 2.002]):
    print(b, np.round(np.linalg.solve(A, b), 3))
print(f"condition number {np.linalg.cond(A):.0f}")
```

```output
[2.0, 2.001] [1. 1.]
[2.0, 2.002] [0. 2.]
condition number 4002
```

A change in the third decimal of the data moves the answer from (1, 1) to (0, 2).

```bench
id: near-singular
title: Two almost-parallel lines
fallback: Tilt one line towards the other and watch the crossing point become extremely sensitive.
```

## The wobbly table

A table on four legs set wide apart stays put if one leg moves slightly. On legs nearly in a line, the same nudge tips it over. The problem, not the carpenter, decides the sensitivity.

## The number

For a matrix it is the ratio of the largest to the smallest **singular value**. It bounds how much a relative error in b can grow in x. As a rule of thumb you lose about log₁₀ κ digits.

```python
for n in (4, 8, 12):
    H = 1 / (np.arange(n)[:, None] + np.arange(n) + 1)     # Hilbert matrix
    x = np.linalg.solve(H, H @ np.ones(n))
    error = np.max(np.abs(x - 1))
    print(f"n={n:2}  condition about 1e{int(np.log10(np.linalg.cond(H)))}  answer good to 3 places: {bool(error < 1e-3)}")
```

```output
n= 4  condition about 1e4  answer good to 3 places: True
n= 8  condition about 1e10  answer good to 3 places: True
n=12  condition about 1e16  answer good to 3 places: False
```

## Do not make it worse

Forming XᵀX **squares** the condition number. Least-squares routines work on X directly.

```python
t = np.linspace(0, 1, 50)
X = np.vander(t, 8)
print(f"cond X about 1e{int(np.log10(np.linalg.cond(X)))}   cond XtX about 1e{int(np.log10(np.linalg.cond(X.T @ X)))}")
```

```output
cond X about 1e5   cond XtX about 1e10
```

Also: solve the system, do not compute an inverse and multiply.

## Making it better

* **Scale features** to similar sizes.
* **Regularise:** adding λI lifts the smallest singular value.
* **Precondition:** transform to an easier equivalent problem.

```python
X = np.column_stack([np.linspace(1000, 2000, 20), np.linspace(0, 1, 20) ** 2])
Z = (X - X.mean(axis=0)) / X.std(axis=0)
print(f"{np.linalg.cond(X):.0f}  {np.linalg.cond(Z):.1f}")
```

```output
6276  7.5
```

A badly conditioned Hessian is what makes gradient descent crawl ([[Gradient Descent]]).

## Conditioning or stability?

Conditioning belongs to the **problem**; stability to the **method**. A stable method on an ill-conditioned problem still gives an uncertain answer.

## Practise

<details><summary>Condition number of an orthogonal matrix?</summary>
1, the best possible.
</details>

## Key terms

* **Condition number:** the worst-case magnification of relative error.
