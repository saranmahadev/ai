A model must be judged on data it did not learn from. So data is split: **training** to fit, **validation** to choose, and **test**, used once, to report.

**You need:** [[What Is Machine Learning]], [[Generalization]] and [[Overfitting in Statistics]].

![A dataset divided into training, validation and test parts, each with its job.](_figures/split.svg)

## The exam picture

Training examples are the homework, validation the practice exam you use to decide how to study, and test the real exam. A practice exam taken twenty times stops measuring what you know.

## Why three

Training error rewards memorising. Validation error is used to pick settings, and by picking the best you fit them to the validation set a little. The test set stays untouched so that one number is still honest.

```python
import numpy as np
rng = np.random.default_rng(1)
def data(n):
    x = rng.uniform(-1, 1, n)
    return x, np.sin(3 * x) + rng.normal(0, 0.3, n)

(x_tr, y_tr), (x_va, y_va), (x_te, y_te) = data(30), data(30), data(1000)
rmse = lambda f, x, y: float(np.sqrt(np.mean((f(x) - y) ** 2)))
models = {}
for degree in (1, 3, 5, 9, 15):
    models[degree] = np.polynomial.Polynomial.fit(x_tr, y_tr, degree)
    print(f"degree {degree:2}  train {rmse(models[degree], x_tr, y_tr):.2f}  validation {rmse(models[degree], x_va, y_va):.2f}")
best = min(models, key=lambda d: rmse(models[d], x_va, y_va))
print("chosen:", best, " test error:", round(rmse(models[best], x_te, y_te), 2))
```

```output
degree  1  train 0.46  validation 0.60
degree  3  train 0.25  validation 0.25
degree  5  train 0.24  validation 0.31
degree  9  train 0.23  validation 0.28
degree 15  train 0.19  validation 15.34
chosen: 3  test error: 0.32
```

Training error only falls with more flexibility. Validation error turns back up.

```bench
id: split-shuffler
title: Train, validate, test
fallback: Choose a polynomial degree using validation error, and count how often you look at the test error.
```

## Peeking has a price

Here every "model" is a coin flip, so none is better than 50%. Pick the best of many on 100 validation examples.

```python
truth = rng.integers(0, 2, 100)
for tries in (1, 10, 1000):
    scores = [np.mean(rng.integers(0, 2, 100) == truth) for _ in range(tries)]
    print(f"best of {tries:4} useless models: {max(scores):.2f}")
```

```output
best of    1 useless models: 0.44
best of   10 useless models: 0.59
best of 1000 useless models: 0.66
```

Pure luck looks like skill. This is why the final number comes from data that played no part in choosing.

## Reading the coin flips

Every candidate is truly 50% right. The best of 1000 scores 66% on 100 examples purely by luck. The more options you try, the more the winning validation score flatters you, which is why the test set must play no part in choosing.

## Split the way you will be used

* **Forecasting:** train on the past, test on the future.
* **Repeated entities** (patients, users): keep each entirely on one side.
* **Duplicates:** remove them before splitting.
* **Little data:** use [[Cross-Validation]].

## Practise

<details><summary>You tuned until the test score improved. What is that score now?</summary>
A validation score: optimistic, and no longer an estimate of new performance.
</details>

## Key terms

* **Validation set:** data used to choose between models.
* **Test set:** data used once for the final estimate.
