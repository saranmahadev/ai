Here the pieces become a program: forward pass, loss, backward pass and update, on a problem no straight line can solve.

**You need:** [[Backpropagation by Hand]] and [[Logistic Regression and the Sigmoid]].

## The problem

Label a point 1 if its two coordinates have opposite signs: the XOR pattern.

```python
import numpy as np
rng = np.random.default_rng(0)
X = rng.uniform(-1, 1, (400, 2))
y = (X[:, 0] * X[:, 1] < 0).astype(float)
X_train, y_train, X_test, y_test = X[:300], y[:300], X[300:], y[300:]
sigmoid = lambda z: 1 / (1 + np.exp(-z))
```

## Why XOR needs a hidden layer

No line separates opposite-sign points from same-sign ones. Each hidden unit draws one line, and the output combines the regions, so the boundary can bend.

## The model

```python
def init(hidden, seed=1):
    r = np.random.default_rng(seed)
    return [r.normal(0, 1, (2, hidden)), np.zeros(hidden), r.normal(0, 1, hidden) / np.sqrt(hidden), 0.0]

def forward(q, X):
    W1, b1, w2, b2 = q
    Z1 = X @ W1 + b1                 # (n, hidden)
    H = np.maximum(Z1, 0)
    return Z1, H, sigmoid(H @ w2 + b2)

def train(hidden, steps=2000, rate=0.3):
    q = init(hidden)
    for step in range(steps):
        Z1, H, p = forward(q, X_train)
        d2 = (p - y_train) / len(y_train)          # (n)
        D1 = np.outer(d2, q[2]) * (Z1 > 0)         # (n, hidden)
        grads = [X_train.T @ D1, D1.sum(axis=0), H.T @ d2, d2.sum()]
        q = [v - rate * g for v, g in zip(q, grads)]
    return q
```

The shapes tell the story: a batch of n, and every gradient shaped like its weight.

## Results

```python
for hidden in (0, 2, 16):
    if hidden == 0:                                # no hidden layer: logistic regression
        w, b = np.zeros(2), 0.0
        for _ in range(2000):
            p = sigmoid(X_train @ w + b)
            w -= 0.3 * X_train.T @ (p - y_train) / 300
            b -= 0.3 * np.mean(p - y_train)
        pred_train, pred_test = sigmoid(X_train @ w + b), sigmoid(X_test @ w + b)
    else:
        q = train(hidden)
        pred_train, pred_test = forward(q, X_train)[2], forward(q, X_test)[2]
    print(f"hidden units {hidden:2}   train {np.mean((pred_train > 0.5) == y_train):.3f}   test {np.mean((pred_test > 0.5) == y_test):.3f}")
```

```output
hidden units  0   train 0.677   test 0.670
hidden units  2   train 0.683   test 0.700
hidden units 16   train 0.993   test 0.980
```

A single straight boundary cannot separate this pattern. Two hidden units do hardly better here: from this starting point, training settles on a poor solution, although two units could in principle do more. With 16 units there are enough bends, and the model generalises to the test points.

## Why the weights start random

If every weight starts at zero, nothing learns properly. Identical units receive identical gradients, so they stay identical, and sixteen of them do the work of one.

## What a framework adds

Automatic gradients, faster hardware and ready-made optimisers. The loop is the same.

## Practise

<details><summary>Why start with random weights?</summary>
To break the symmetry between hidden units.
</details>

## Key terms

* **Hidden layer:** the layer between input and output.
* **Symmetry breaking:** giving units different starting weights so they learn different things.
