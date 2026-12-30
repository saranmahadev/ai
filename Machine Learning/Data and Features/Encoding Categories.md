Models compute with numbers, so "Paris" must become one. The choice of code states something about the categories, whether you meant it or not.

**You need:** [[Scaling and Normalisation]] and [[Vector Operations]].

## Integer or one-hot

```python
import numpy as np
cities = ["Paris", "Tokyo", "Lima", "Oslo"]
codes = np.arange(4)
onehot = np.eye(4)
print("integer: Paris-Tokyo", abs(codes[0] - codes[1]), " Paris-Oslo", abs(codes[0] - codes[3]))
print("one-hot: Paris-Tokyo", round(float(np.linalg.norm(onehot[0] - onehot[1])), 3), " Paris-Oslo", round(float(np.linalg.norm(onehot[0] - onehot[3])), 3))
```

```output
integer: Paris-Tokyo 1  Paris-Oslo 3
one-hot: Paris-Tokyo 1.414  Paris-Oslo 1.414
```

Integers claim an order and spacing. One-hot says all differ equally. Use integers only when the order is real (S, M, L), and then check the spacing is reasonable.

## The hidden claim

Coding Paris, Tokyo, Oslo as 1, 2, 3 tells a model that Tokyo lies between the other two and that Oslo is three times Paris. A linear model will try to use that nonsense.

## Many categories

Thousands of product IDs make thousands of columns. Options: group rare values into "other", **hash** into a fixed number of columns, learn an **embedding**, or replace each category by the average of the target (**target encoding**).

## The target-encoding trap

Here the category carries **no information at all**.

```python
rng = np.random.default_rng(0)
n, k = 1000, 400
category = rng.integers(0, k, n)
y = rng.integers(0, 2, n).astype(float)

def means(cat, target):
    total, count = np.bincount(cat, target, k), np.bincount(cat, minlength=k)
    return np.divide(total, count, out=np.full(k, 0.5), where=count > 0)

naive = means(category, y)[category]                      # each row sees its own answer
fold = rng.integers(0, 5, n)
honest = np.empty(n)
for f in range(5):
    honest[fold == f] = means(category[fold != f], y[fold != f])[category[fold == f]]
for name, feature in (("naive", naive), ("out-of-fold", honest)):
    print(f"{name:12} correlation with the answer {np.corrcoef(feature, y)[0, 1]:.2f}")
```

```output
naive        correlation with the answer 0.62
out-of-fold  correlation with the answer 0.07
```

The naive version manufactured a strong feature out of noise: leakage. Compute each row's encoding from **other** rows.

## Why the naive version leaks

If a category appears once, its target average **is** that row's answer. The model reads the answer from the feature. Computing the average from other rows removes the shortcut, and the correlation drops from 0.62 to 0.07, about what noise deserves.

## Unseen categories

New values appear after training. Decide in advance what they map to.

## Dates and cycles

Hour 23 and hour 0 are neighbours. Encode cycles as a pair, sine and cosine.

```python
def clock(h):
    return np.array([np.sin(2 * np.pi * h / 24), np.cos(2 * np.pi * h / 24)])
print(round(float(np.linalg.norm(clock(23) - clock(0))), 3), round(float(np.linalg.norm(clock(12) - clock(0))), 3))
```

```output
0.261 2.0
```

## Practise

<details><summary>Why can one column be dropped from a one-hot set in a linear model with an intercept?</summary>
The columns add to 1, duplicating the intercept.
</details>

## Key terms

* **One-hot:** one 0/1 column per category.
* **Target encoding:** replacing a category by its average label.
