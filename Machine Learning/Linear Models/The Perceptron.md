The **perceptron** ([Frank Rosenblatt, 1958](https://doi.org/10.1037/h0042519)) is a linear classifier that learns only from its mistakes.

**You need:** [[Logistic Regression as a Classifier]] and [[Dot Product]].

## The rule

Predict the sign of w·x + b, with labels ±1. On a mistake:

$$w \leftarrow w + yx, \qquad b \leftarrow b + y$$

The score for that example rises by y(‖x‖² + 1), in the right direction.

## In code

```python
import numpy as np
def perceptron(X, y, epochs=1000):
    w, b, mistakes = np.zeros(X.shape[1]), 0.0, 0
    for epoch in range(1, epochs + 1):
        wrong = 0
        for xi, yi in zip(X, y):
            if yi * (w @ xi + b) <= 0:
                w, b, wrong = w + yi * xi, b + yi, wrong + 1
        mistakes += wrong
        if wrong == 0:
            return w, b, epoch, mistakes
    return w, b, None, mistakes

print(perceptron(np.array([[1.0, 3], [3, 1]]), [1, -1]))
```

```output
(array([-2.,  2.]), 0.0, 2, 2)
```

## Learning from mistakes only

A correct answer changes nothing. A wrong one tilts the line towards getting that point right. It is perhaps the simplest learning rule that provably works, when a separating line exists.

## The convergence theorem

If some line separates the data with margin γ, and every point has norm at most R, the number of mistakes is at most (R/γ)² (Novikoff, 1962). Narrow gaps take longer.

```python
rng = np.random.default_rng(0)
for gap in (1.0, 0.2, 0.05):
    X = rng.uniform(-1, 1, (300, 2))
    X = X[np.abs(X[:, 0] - X[:, 1]) > gap][:100]
    y = np.where(X[:, 0] > X[:, 1], 1, -1)
    _, _, epoch, mistakes = perceptron(X, y)
    print(f"gap {gap:4}: {mistakes:3} mistakes over {epoch} passes")
```

```output
gap  1.0:   2 mistakes over 2 passes
gap  0.2:   6 mistakes over 2 passes
gap 0.05:  14 mistakes over 2 passes
```

## Where it fails

XOR has no separating line, so it never stops.

```python
xor = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float)
_, _, epoch, mistakes = perceptron(xor, [-1, 1, 1, -1])
print("finished:", epoch is not None, " mistakes after 1000 passes:", mistakes)
```

```output
finished: False  mistakes after 1000 passes: 4000
```

Minsky and Papert's 1969 book *Perceptrons* made limits of this kind well known. Layers of units remove them ([[Neural Networks]]).

## Reading the gaps

Mistakes rise from 2 to 14 as the gap between classes narrows from 1.0 to 0.05, matching the bound's dependence on the margin. On XOR it makes 4,000 mistakes in 1,000 passes and would continue for ever: each fix undoes another.

## Weaknesses

It stops at **any** separating line, gives no probabilities and does not settle on non-separable data. [[Support Vector Machines]] choose the best line; logistic regression gives probabilities.

## Practise

<details><summary>Does a correct example change the weights?</summary>
No.
</details>

## Key terms

* **Linearly separable:** some line splits the classes without error.
