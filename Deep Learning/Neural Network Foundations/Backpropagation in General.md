**Backpropagation** computes the gradient of the loss with respect to every weight in one backward sweep.

**You need:** [[The Multilayer Feedforward Network]], [[Backpropagation by Hand]] and [[Matrix Calculus for Machine Learning]].

## The idea before the symbols

To know how a weight affects the loss, you need to know how the unit it feeds affects the loss, which depends on the units that one feeds, and so on to the end. Starting at the end and working backwards computes each of those once and reuses it.

## The recursion

With z⁽ˡ⁾ = H⁽ˡ⁻¹⁾W⁽ˡ⁾ + b⁽ˡ⁾ and δ⁽ˡ⁾ = ∂L/∂z⁽ˡ⁾:

1. at the output (softmax with cross-entropy): δ = (P − Y)/n,
2. weight gradients: ∂W⁽ˡ⁾ = H⁽ˡ⁻¹⁾ᵀδ⁽ˡ⁾, ∂b⁽ˡ⁾ = sum of δ⁽ˡ⁾ over the batch,
3. one layer back: δ⁽ˡ⁻¹⁾ = (δ⁽ˡ⁾W⁽ˡ⁾ᵀ) ⊙ f′(z⁽ˡ⁻¹⁾).

Each δ is reused, so the whole gradient costs about twice a forward pass.

## An MLP in NumPy

```python
import numpy as np
rng = np.random.default_rng(0)

def spirals(n):                                   # two interleaved spirals
    y = rng.integers(0, 2, n)
    r = rng.uniform(0.1, 1, n)
    a = 3.5 * r + np.pi * y + rng.normal(0, 0.15, n)
    return np.c_[r * np.cos(a), r * np.sin(a)], y

def init(sizes, seed=1):
    r = np.random.default_rng(seed)
    return [[r.normal(0, np.sqrt(2 / a), (a, b)), np.zeros(b)] for a, b in zip(sizes, sizes[1:])]

def forward(net, X):
    hs = [X]
    for i, (W, b) in enumerate(net):
        z = hs[-1] @ W + b
        hs.append(np.maximum(z, 0) if i < len(net) - 1 else z)
    return hs

def loss_and_grads(net, X, y):
    hs = forward(net, X)
    z = hs[-1] - hs[-1].max(axis=1, keepdims=True)
    P = np.exp(z) / np.exp(z).sum(axis=1, keepdims=True)
    loss = -np.mean(np.log(P[np.arange(len(y)), y]))
    delta = (P - np.eye(2)[y]) / len(y)
    grads = []
    for i in range(len(net) - 1, -1, -1):
        W, b = net[i]
        grads.append((hs[i].T @ delta, delta.sum(axis=0)))
        if i:
            delta = (delta @ W.T) * (hs[i] > 0)
    return loss, grads[::-1]
```

## Check the gradient

```python
X, y = spirals(20)
net = init([2, 5, 2])
_, grads = loss_and_grads(net, X, y)
W = net[0][0]
W[1, 2] += 1e-6; up = loss_and_grads(net, X, y)[0]
W[1, 2] -= 2e-6; down = loss_and_grads(net, X, y)[0]
W[1, 2] += 1e-6
print(f"backprop {grads[0][0][1, 2]:.6f}   finite difference {(up - down) / 2e-6:.6f}")
```

```output
backprop 0.024136   finite difference 0.024136
```

## Train it

```python
(X, y), (T, t) = spirals(600), spirals(2000)
net = init([2, 64, 64, 2])
velocity = [[0, 0] for _ in net]
for step in range(1, 2001):
    rows = rng.integers(0, len(y), 64)
    loss, grads = loss_and_grads(net, X[rows], y[rows])
    for layer, v, g in zip(net, velocity, grads):
        for k in range(2):
            v[k] = 0.9 * v[k] - 0.05 * g[k]
            layer[k] += v[k]
    if step in (1, 100, 500, 2000):
        print(f"step {step:4}  batch loss {loss:.3f}  test accuracy {np.mean(forward(net, T)[-1].argmax(axis=1) == t):.3f}")
```

```output
step    1  batch loss 0.624  test accuracy 0.823
step  100  batch loss 0.007  test accuracy 0.997
step  500  batch loss 0.001  test accuracy 0.999
step 2000  batch loss 0.000  test accuracy 1.000
```

This is a complete deep-learning system: data, model, loss, gradient, optimiser and held-out evaluation.

## Why check the gradient

A wrong gradient rarely crashes: the network just learns badly. Nudging one weight by a tiny amount and watching the loss gives the same number without using any of the backward code: here both give 0.024136. Check a few weights in every layer whenever you write gradients by hand.

## Memory

The backward pass needs every layer's outputs, so training memory grows with depth and batch size. Frameworks record the operations and derive this automatically ([[Automatic Differentiation]]).

## Practise

<details><summary>Why start the weights at random and not at zero?</summary>
Identical units would receive identical gradients and stay identical.
</details>

## Key terms

* **Delta:** the loss gradient at a layer's pre-activation.
