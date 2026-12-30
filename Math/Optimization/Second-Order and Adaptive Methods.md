Gradients say which way is down. **Curvature** says how far to go. Methods differ in how much curvature they use and what it costs.

**You need:** [[Momentum and Adam]], [[Hessian]] and [[Taylor Approximation]].

## Newton's method

Fit the quadratic Taylor model and jump to its bottom:

$$w \leftarrow w - H^{-1} \nabla L$$

On a quadratic loss it lands in **one step**, whatever the condition number.

```python
import numpy as np
rng = np.random.default_rng(0)
X = rng.normal(size=(200, 2)) * np.array([3.0, 0.5])     # two features on very different scales
y = X @ np.array([1.0, -2.0]) + rng.normal(0, 0.1, 200)

def loss(w): return float(np.mean((X @ w - y) ** 2))
def grad(w, idx=slice(None)): return 2 * X[idx].T @ (X[idx] @ w - y[idx]) / len(y[idx])

H = 2 * X.T @ X / len(y)
w = -np.linalg.solve(H, grad(np.zeros(2)))
print(np.round(w, 4), round(loss(w), 4))
```

```output
[ 0.9983 -1.9761] 0.0098
```

## Slope and bend

The slope says which way to go; the bend says how far. On a tight curve take a short step, on a gentle one a long one. Newton uses the bend; adaptive methods guess it cheaply.

## Why not always

With n parameters the Hessian has n² entries and solving costs about n³. Newton also heads for saddles as readily as minima, and needs a safeguard far from the answer.

## Cheaper curvature

| Method | Idea | Memory |
| --- | --- | --- |
| conjugate gradient | search directions that do not undo each other; uses only Hessian-vector products | a few vectors |
| BFGS | build up an inverse-Hessian estimate from gradient changes | n² |
| L-BFGS | keep only the last few changes | a few vectors |
| Gauss–Newton | curvature from the model's Jacobian | for least squares |

```python
def conjugate_gradient(A, b, steps):
    x, r = np.zeros_like(b), b.copy()
    d = r.copy()
    for _ in range(steps):
        alpha = (r @ r) / (d @ A @ d)
        x, r_new = x + alpha * d, r - alpha * (A @ d)
        d = r_new + (r_new @ r_new) / (r @ r) * d
        r = r_new
    return x

b = -grad(np.zeros(2))
for k in (1, 2):
    print(k, round(loss(conjugate_gradient(H, b, k)), 4))
```

```output
1 0.9494
2 0.0098
```

In n dimensions, exact arithmetic needs at most n steps.

## Adaptive first-order methods

They estimate a diagonal scale from past gradients. **AdaGrad** (2011) sums all squared gradients, so steps only shrink; **RMSProp** forgets old ones; **Adam** adds momentum.

```python
g2_ada, g2_rms = 0.0, 0.0
for t in range(1, 1001):
    g2_ada += 1.0
    g2_rms = 0.9 * g2_rms + 0.1
    if t in (1, 100, 1000):
        print(t, "adagrad step", round(1 / g2_ada ** 0.5, 3), " rmsprop step", round(1 / g2_rms ** 0.5, 3))
```

```output
1 adagrad step 1.0  rmsprop step 3.162
100 adagrad step 0.1  rmsprop step 1.0
1000 adagrad step 0.032  rmsprop step 1.0
```

## Choosing

| Situation | Start with |
| --- | --- |
| small smooth problem, full data | L-BFGS |
| convex, many examples | SGD with a decaying rate |
| deep network, especially a transformer | AdamW |
| image network with time to tune | SGD with momentum |

## Practise

<details><summary>Why is Newton's method rarely used to train large networks?</summary>
The Hessian is too large to form or invert, mini-batch estimates of it are noisy, and saddles attract it.
</details>

## Key terms

* **Second-order method:** one that uses curvature.
* **Preconditioning:** rescaling the problem so that it is better conditioned.
