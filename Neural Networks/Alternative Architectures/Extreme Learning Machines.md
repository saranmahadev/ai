Give a one-hidden-layer network **random** hidden weights, leave them, and solve for the output weights. Training takes one linear solve.

**You need:** [[Radial Basis Function Networks]].

## Why random features can work

A random hidden layer spreads the data into many new coordinates. With enough of them, classes that were tangled in the original space become separable by a straight boundary, and finding the best straight boundary is a solved problem.

## On digits

```python
import numpy as np
from sklearn.datasets import load_digits
digits = load_digits()
X, y = digits.data / 16.0, digits.target
rng = np.random.default_rng(0)
order = rng.permutation(1797)
tr, te = order[:1200], order[1200:]

for hidden in (50, 200, 1000):
    W, b = rng.normal(0, 1, (64, hidden)), rng.normal(0, 1, hidden)
    H = np.tanh(X @ W + b)
    T = np.eye(10)[y]
    out = np.linalg.solve(H[tr].T @ H[tr] + 1.0 * np.eye(hidden), H[tr].T @ T[tr])   # ridge regression
    print(f"{hidden:4} random units: test accuracy {np.mean((H[te] @ out).argmax(1) == y[te]):.3f}")
```

```output
  50 random units: test accuracy 0.873
 200 random units: test accuracy 0.963
1000 random units: test accuracy 0.985
```

Enough random features, plus a linear model, go a long way on small problems.

## Reading the three sizes

Going from 50 to 200 units lifts accuracy from 0.873 to 0.963, and five times more again only to 0.985. Width buys less and less, because many random features duplicate one another. A trained layer gets there with fewer units, at the cost of iterative training.

## Perspective

The idea of random hidden features long predates the name "extreme learning machine" (Huang and others, 2006), for example Schmidt and others (1992) and random vector functional-link networks, and the naming has been disputed. See also [random kitchen sinks](https://papers.nips.cc/paper/2008/hash/0efe32849d230d7f53049ddc4a4b0c60-Abstract.html) (Rahimi and Recht, 2008).

Its limit: features are never adapted to the task, so hard problems need very many of them. Learning features is what [[Backpropagation by Hand|backpropagation]] adds.

## Practise

<details><summary>Why is training so fast?</summary>
Only a linear system is solved; nothing is iterated through the hidden layer.
</details>

## Key terms

* **Random features:** fixed random functions of the input used as inputs to a linear model.
