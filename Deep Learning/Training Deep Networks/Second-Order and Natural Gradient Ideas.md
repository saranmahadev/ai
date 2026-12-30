The gradient gives the slope. **Second-order** methods also use curvature, to decide how far to go in each direction.

**You need:** [[Hessian]] and [[Gradient Descent]].

## What curvature adds

The gradient says which way is down. Curvature says how quickly the slope itself is changing, which tells you how far you can go before it turns upward again.

## Newton's method

$$w \leftarrow w - H^{-1}g$$

On a quadratic it reaches the minimum in one step, however stretched the bowl.

```python
import numpy as np
H = np.array([[1000.0, 0], [0, 1.0]])
w = np.array([1.0, 1.0])
print("Newton:", w - np.linalg.solve(H, H @ w))
for _ in range(100):
    w = w - 0.0019 * (H @ w)
print("100 gradient steps:", np.round(w, 3))
```

```output
Newton: [0. 0.]
100 gradient steps: [0.    0.827]
```

```bench
id: newton-vs-gd
title: One Newton step vs many gradient-descent steps
fallback: Stretch a bowl and compare Newton's single step with the path of gradient descent.
```

## Why not for networks

```python
n = 1e8
print(f"gradient: {n * 4 / 1e9:.1f} GB    Hessian: {n * n * 4 / 1e15:.0f} petabytes")
```

```output
gradient: 0.4 GB    Hessian: 40 petabytes
```

Solving with it costs far more still. And away from a minimum, curvature can be negative, so Newton may head for a saddle.

## Reading the two sizes

The gradient has one number per weight, 0.4 GB here. The Hessian has one per **pair** of weights: a hundred million times more, 40 petabytes. That squared growth is why practical methods keep only a diagonal, a few recent steps or per-layer blocks.

## Cheaper approximations

* **Diagonal:** one number per weight; Adam's scaling is a rough relative.
* **L-BFGS:** builds curvature from recent steps; good for small, noise-free problems.
* **Natural gradient:** measures step size by how much the model's **predictions** change (Amari, 1998).
* **K-FAC:** factorises the curvature layer by layer ([Martens and Grosse, 2015](https://arxiv.org/abs/1503.05671)).

## Practise

<details><summary>Why does Newton handle a stretched bowl so well?</summary>
Dividing by curvature makes every direction look equally round.
</details>

## Key terms

* **Natural gradient:** the steepest direction measured in terms of the model's distribution.
