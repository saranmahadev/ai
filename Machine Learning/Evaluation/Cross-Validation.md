One validation split gives a noisy score. **k-fold cross-validation** uses every example for validation once and averages.

**You need:** [[Train, Validation and Test Sets]], [[Confidence Intervals]] and [[Estimation and Bias]].

![Five rows of five blocks; a different block is held out for validation in each row.](_figures/folds.svg)

```python
import numpy as np
rng = np.random.default_rng(0)
x = rng.uniform(-1, 1, 60)
y = np.sin(3 * x) + rng.normal(0, 0.3, 60)

def rmse(train, test, degree):
    f = np.polynomial.Polynomial.fit(x[train], y[train], degree)
    return np.sqrt(np.mean((f(x[test]) - y[test]) ** 2))

def cross_validate(degree, k=5):
    folds = np.array_split(rng.permutation(60), k)
    return np.array([rmse(np.concatenate(folds[:i] + folds[i + 1:]), folds[i], degree) for i in range(k)])

print("five single splits:", [round(float(rmse(p[:48], p[48:], 3)), 2) for p in (rng.permutation(60) for _ in range(5))])
for degree in (1, 3, 9):
    s = cross_validate(degree)
    print(f"degree {degree}: {s.mean():.2f} ± {s.std():.2f} across folds")
```

```output
five single splits: [0.35, 0.34, 0.29, 0.33, 0.35]
degree 1: 0.54 ± 0.04 across folds
degree 3: 0.33 ± 0.06 across folds
degree 9: 0.32 ± 0.05 across folds
```

```bench
id: k-fold
title: Rotate the validation fold
fallback: Step through the folds and watch the scores vary and average.
```

## Reading the two outputs

Single splits of the same setting range from 0.29 to 0.35, which is as large as differences you might want to detect. Averaged over folds, degree 1 is clearly worse (0.54), while 3 and 9 (0.33, 0.32) differ by less than their spread.

## Variants

* **Stratified:** keep class shares equal in each fold.
* **Grouped:** keep one person's rows in one fold.
* **Time series:** walk forward ([[Time-Series Data and Leakage]]).
* **Leave-one-out:** k = n; expensive.

## The leak, measured

The data here is noise, so no method can truly beat 0.50.

```python
r_ = np.random.default_rng(1)
noise = r_.normal(size=(100, 5000))                       # 5,000 features of pure noise
coin = r_.integers(0, 2, 100)                             # labels: coin flips

def pick(rows):
    gap = noise[rows][coin[rows] == 1].mean(0) - noise[rows][coin[rows] == 0].mean(0)
    return np.argsort(-np.abs(gap))[:20], np.sign(gap)

def score(select_inside):
    right = 0
    everything = pick(np.arange(100))
    for fold in np.array_split(r_.permutation(100), 5):
        train = np.setdiff1d(np.arange(100), fold)
        cols, sign = pick(train) if select_inside else everything
        cut = np.median(noise[train][:, cols] @ sign[cols])
        right += np.sum((noise[fold][:, cols] @ sign[cols] > cut) == coin[fold])
    return right / 100

print(f"choose features on all the data first: accuracy {score(False):.2f}")
print(f"choose features inside each fold:      accuracy {score(True):.2f}")
```

```output
choose features on all the data first: accuracy 0.94
choose features inside each fold:      accuracy 0.55
```

Choosing the 20 "best" features before splitting lets the validation rows help choose them. The score looks excellent and means nothing. Done inside each fold, the result is close to a coin toss, which is the truth.

## Two rules

Every step that learns from data (scaling, selection, encoding) goes **inside** the fold. And if you use cross-validation to choose settings, the winning score is optimistic: use **nested** cross-validation or a final test set.

The fold scores share training data, so the spread understates the true uncertainty.

## Practise

<details><summary>How many models are trained in 5-fold over 20 settings?</summary>
100.
</details>

## Key terms

* **Fold:** one of the k parts.
