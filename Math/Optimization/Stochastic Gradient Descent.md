The full gradient needs every example. **Stochastic gradient descent** estimates it from a small random **mini-batch**, and takes many cheap steps instead of a few dear ones.

**You need:** [[Gradient Descent]], [[Loss Functions]] and [[Sums and Products]].

## Why it is allowed

The loss is an average, so the gradient of a random batch is right **on average** (unbiased). Its noise falls like 1/√(batch size).

```python
import numpy as np
rng = np.random.default_rng(0)
X = rng.normal(size=(200, 2)) * np.array([3.0, 0.5])     # two features on very different scales
y = X @ np.array([1.0, -2.0]) + rng.normal(0, 0.1, 200)

def loss(w): return float(np.mean((X @ w - y) ** 2))
def grad(w, idx=slice(None)): return 2 * X[idx].T @ (X[idx] @ w - y[idx]) / len(y[idx])

w = np.zeros(2)
full = grad(w)
for size in (1, 8, 64):
    estimates = np.array([grad(w, rng.integers(0, 200, size)) for _ in range(5000)])
    print(f"batch {size:3}  mean {np.round(estimates.mean(axis=0), 1)}  spread {np.round(estimates.std(axis=0), 2)}")
print("full", np.round(full, 1))
```

```output
batch   1  mean [-16.6   0.8]  spread [24.62  3.53]
batch   8  mean [-17.    0.9]  spread [8.66 1.25]
batch  64  mean [-17.2   0.9]  spread [3.14 0.44]
full [-17.1   0.9]
```

## Asking a sample

To find which way a crowd wants to go you need not poll everyone. A random handful gives roughly the right direction, and you can act on it at once and ask again.

## Train with it

Shuffle, cut into batches, step on each. One pass through the data is an **epoch**.

```python
def sgd(size, rate, epochs=5, seed=1):
    order, w = np.random.default_rng(seed), np.zeros(2)
    for epoch in range(epochs):
        idx = order.permutation(200)
        for i in range(0, 200, size):
            w -= rate * grad(w, idx[i:i + size])
    return w

for size in (200, 20, 2):
    w = sgd(size, 0.05)
    print(f"batch {size:3}  updates {5 * 200 // size:4}  loss {loss(w):.4f}")
```

```output
batch 200  updates    5  loss 0.7812
batch  20  updates   50  loss 0.0830
batch   2  updates  500  loss 0.0099
```

For the same amount of data read, many small steps got much further.

## The noise

With a constant rate the weights keep jittering around the minimum; lowering the rate calms them. [Robbins and Monro (1951)](https://doi.org/10.1214/aoms/1177729586) gave the classical condition: rates whose sum is infinite but whose squares have a finite sum.

The jitter can also help leave saddles.

## Choosing a batch size

Larger batches use parallel hardware well and are less noisy; very large ones give diminishing returns, since halving the noise costs four times the batch. When the batch grows, the learning rate often should too.

## Practise

<details><summary>Why shuffle each epoch?</summary>
Ordered data (all of one class first) would make batches unrepresentative.
</details>

## Key terms

* **Mini-batch:** the examples used for one step.
* **Epoch:** one pass over the data.
