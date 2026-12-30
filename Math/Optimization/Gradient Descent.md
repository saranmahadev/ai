**Gradient descent** repeats one rule: step a little against the gradient. It is how nearly every model is trained.

**You need:** [[Gradients]], [[Vector Operations]] and [[Loss Functions]].

## The rule

$$w \leftarrow w - \eta\, \nabla L(w)$$

η is the **learning rate**.

## Why it goes down

For a small step, L(w − ηg) ≈ L(w) − η‖g‖². If the slope never changes faster than a rate M (L is **M-smooth**), then exactly

$$L(w - \eta g) \le L(w) - \eta\left(1 - \tfrac{\eta M}{2}\right)\lVert g\rVert^2$$

so every step with η < 2/M lowers the loss.

```bench
id: descent-path
title: Roll downhill
fallback: Start at different points and watch gradient descent follow the slope to a low point.
```

## Why step against the gradient

The gradient points where the loss rises fastest, so its opposite is where it falls fastest, very close to where you stand. Take one small step, then ask again, because the direction changes as you move.

## A model to train

```python
import numpy as np
rng = np.random.default_rng(0)
X = rng.normal(size=(200, 2)) * np.array([3.0, 0.5])     # two features on very different scales
y = X @ np.array([1.0, -2.0]) + rng.normal(0, 0.1, 200)

def loss(w): return float(np.mean((X @ w - y) ** 2))
def grad(w, idx=slice(None)): return 2 * X[idx].T @ (X[idx] @ w - y[idx]) / len(y[idx])

w = np.zeros(2)
for step in range(1, 201):
    w -= 0.1 * grad(w)
    if step in (1, 10, 50, 100, 200):
        print(f"step {step:3}  w {np.round(w, 3)}  loss {loss(w):.4f}")
```

```output
step   1  w [ 1.711 -0.085]  loss 5.5458
step  10  w [ 0.937 -0.796]  loss 0.3852
step  50  w [ 0.997 -1.828]  loss 0.0154
step 100  w [ 0.998 -1.965]  loss 0.0099
step 200  w [ 0.998 -1.976]  loss 0.0098
```

The first weight is found almost at once. The second crawls.

## Why it crawls

The curvature is the Hessian 2XᵀX/n. Its largest eigenvalue limits the step size; its smallest sets the speed of the slowest direction.

```python
values = np.linalg.eigvalsh(2 * X.T @ X / len(y))
print(np.round(values, 3), "condition number", round(float(values[1] / values[0]), 1))
print("largest safe step", round(float(2 / values[1]), 3))
```

```output
[ 0.506 17.437] condition number 34.5
largest safe step 0.115
```

The ratio is the **condition number**. Rescaling the features to similar size removes most of the problem.

```python
Z = X / X.std(axis=0)
w = np.zeros(2)
for step in range(20):
    w -= 0.4 * 2 * Z.T @ (Z @ w - y) / len(y)
print(round(float(np.mean((Z @ w - y) ** 2)), 4))
```

```output
0.0098
```

## When to stop

When the gradient is tiny, the loss on held-out data stops improving, or the budget runs out.

## Practise

<details><summary>Loss rises at every step. What is the likely cause?</summary>
The learning rate is too large, or the gradient has the wrong sign.
</details>

## Key terms

* **Gradient descent:** repeated steps against the gradient.
* **Condition number:** ratio of largest to smallest curvature.
