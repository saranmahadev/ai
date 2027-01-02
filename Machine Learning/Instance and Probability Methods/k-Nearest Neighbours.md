To classify a new point, find the **k** most similar training examples and let them vote. There is no training: the data is the model.

**You need:** [[Scaling and Normalisation]], [[Norms and Distance]] and [[Train, Validation and Test Sets]].

## From scratch

```python
import numpy as np
rng = np.random.default_rng(0)
def moons(n, noise=0.25):
    y = rng.integers(0, 2, n)
    t = rng.uniform(0, np.pi, n)
    X = np.where(y[:, None] == 0, np.c_[np.cos(t), np.sin(t)], np.c_[1 - np.cos(t), 0.5 - np.sin(t)])
    return X + rng.normal(0, noise, (n, 2)), y

def knn(X, y, queries, k):
    d = ((queries[:, None] - X[None]) ** 2).sum(axis=2)
    nearest = np.argsort(d, axis=1)[:, :k]
    return (y[nearest].mean(axis=1) > 0.5).astype(int)

X, y = moons(200)
T, t = moons(2000)
for k in (1, 5, 15, 51, 151):
    print(f"k={k:3}  train {np.mean(knn(X, y, X, k) == y):.2f}  test {np.mean(knn(X, y, T, k) == t):.2f}")
```

```output
k=  1  train 1.00  test 0.93
k=  5  train 0.97  test 0.94
k= 15  train 0.97  test 0.94
k= 51  train 0.93  test 0.91
k=151  train 0.74  test 0.73
```

At k = 1 each training point is its own neighbour, so training accuracy is perfect and meaningless. Very large k blurs the shape away. Choose k on validation data.

```bench
id: knn-regions
title: Who are your neighbours?
fallback: Change k and watch the decision regions go from jagged to smooth.
```

## Reading the values of k

At k = 1 training accuracy is 1.00 and test 0.93. Between 5 and 15 test accuracy peaks at 0.94. At 151 it falls to 0.73: the vote covers so much of the data that it mostly reports which class is common.

## Choices that matter

* **Scale** the features, or one dominates the distance.
* **The distance:** Euclidean, or cosine for text and embeddings.
* **Weighting:** closer neighbours can count for more.
* For regression, average the neighbours' values.

## Costs and limits

Each prediction compares with every stored example: n × d operations. Trees and approximate indexes speed this up. In many dimensions, neighbours stop being near ([[The Curse of Dimensionality]]).

With unlimited data, the 1-nearest-neighbour error is at most twice the best possible error ([Cover and Hart, 1967](https://doi.org/10.1109/TIT.1967.1053964)).

## Practise

<details><summary>What does kNN predict when k equals the number of training points?</summary>
The majority class, always.
</details>

## Key terms

* **Lazy learner:** does its work at prediction time.
