Models are written with vectors and matrices, so their gradients are too. A few results, plus a habit of checking shapes, cover most of what you will meet.

**You need:** [[Gradients]], [[Jacobian]] and [[Matrix Multiplication]].

## The shape rule

The gradient of a **scalar** loss with respect to any array has **the same shape** as that array. Each entry says how the loss moves with that entry.

## Four results

| Function of x | Gradient |
| --- | --- |
| aᵀx | a |
| xᵀx | 2x |
| xᵀAx | (A + Aᵀ)x |
| ‖Ax − b‖² | 2Aᵀ(Ax − b) |

Each follows by writing the sum out and differentiating one xₖ. For the first: ∂(∑ aᵢxᵢ)/∂xₖ = aₖ.

Setting the last one to zero gives AᵀAx = Aᵀb, the normal equations of [[Least Squares]], found again by calculus.

```python
import numpy as np
rng = np.random.default_rng(0)
A, b, x = rng.normal(size=(5, 3)), rng.normal(size=5), rng.normal(size=3)

def numerical(f, x, h=1e-6):
    g = np.zeros_like(x)
    for i in np.ndindex(x.shape):
        e = np.zeros_like(x); e[i] = h
        g[i] = (f(x + e) - f(x - e)) / (2 * h)
    return g

loss = lambda v: np.sum((A @ v - b) ** 2)
print(np.allclose(2 * A.T @ (A @ x - b), numerical(loss, x), atol=1e-5))
```

```output
True
```

## The check that saves hours

Before debugging values, check shapes. The gradient of a 4 × 3 weight matrix must be 4 × 3. If a formula gives 3 × 4, a transpose is missing.

## A linear layer

Let Y = XW, with X of shape (batch, in) and W of shape (in, out). Suppose G = ∂L/∂Y has arrived from the layers above. Then

∂L/∂W = XᵀG  and  ∂L/∂X = GWᵀ

The shapes leave no other sensible arrangement: XᵀG is (in, out), like W.

```python
X, W, T = rng.normal(size=(8, 4)), rng.normal(size=(4, 3)), rng.normal(size=(8, 3))
loss_w = lambda W: np.sum((X @ W - T) ** 2)
G = 2 * (X @ W - T)
print((X.T @ G).shape, np.allclose(X.T @ G, numerical(loss_w, W), atol=1e-5))
```

```output
(4, 3) True
```

## Softmax with cross-entropy

For scores z, probabilities p = softmax(z) and a one-hot truth y, the gradient of the loss with respect to z is simply **p − y**, the many-class version of the sigmoid result.

```python
def cross_entropy(z):
    p = np.exp(z - z.max()); p /= p.sum()
    return -np.log(p[1])                      # the true class is number 1

z = np.array([2.0, 1.0, 0.1])
p = np.exp(z) / np.exp(z).sum()
print(np.round(p - np.array([0, 1, 0]), 4))
print(np.round(numerical(cross_entropy, z), 4))
```

```output
[ 0.659  -0.7576  0.0986]
[ 0.659  -0.7576  0.0986]
```

## Practise

<details><summary>What is the gradient of λ‖w‖²?</summary>
2λw, which shrinks every weight towards zero at each step ("weight decay").
</details>

## Key terms

* **Shape rule:** a gradient has the shape of what it is taken with respect to.
* **One-hot:** a vector with a single 1 marking the class.
