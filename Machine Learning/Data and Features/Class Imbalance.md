Fraud, disease and failures are rare. When one class is 1% of the data, a model can be 99% accurate by never finding it.

**You need:** [[Train, Validation and Test Sets]] and [[Logistic Regression and the Sigmoid]].

## Accuracy misleads

```python
import numpy as np
rng = np.random.default_rng(0)
def data(n):
    y = (rng.random(n) < 0.02).astype(float)
    x = rng.normal(np.where(y == 1, 2.0, 0.0), 1.0)
    return np.column_stack([np.ones(n), x]), y

A, y = data(20_000)
T, t = data(100_000)
print("always say no:", np.mean(t == 0).round(3))
```

```output
always say no: 0.98
```

Count instead what share of the rare cases are found (**recall**) and what share of alarms are right (**precision**).

```python
def fit(weights):
    w = np.zeros(2)
    for _ in range(4000):
        p = 1 / (1 + np.exp(-A @ w))
        w -= 0.5 * A.T @ (weights * (p - y)) / weights.sum()
    return w

def report(name, w, threshold):
    flag = 1 / (1 + np.exp(-T @ w)) > threshold
    found = np.sum(flag & (t == 1))
    print(f"{name:24} recall {found / t.sum():.2f}   precision {found / max(flag.sum(), 1):.2f}")

plain = fit(np.ones(len(y)))
heavy = fit(np.where(y == 1, (y == 0).sum() / y.sum(), 1.0))
report("plain, threshold 0.5", plain, 0.5)
report("class weights, 0.5", heavy, 0.5)
report("plain, threshold 0.1", plain, 0.1)
```

```output
plain, threshold 0.5     recall 0.14   precision 0.73
class weights, 0.5       recall 0.85   precision 0.09
plain, threshold 0.1     recall 0.54   precision 0.27
```

Weighting the rare class and lowering the threshold both trade precision for recall. Often the threshold alone does the job ([[Precision, Recall and F1]]).

## Two errors, two prices

A missed fraud loses money; a false alarm annoys a customer. No setting removes both, so decide which you can afford. The three rows below are three such decisions from the same data.

## Resampling

Copying rare cases (**oversampling**) or dropping common ones (**undersampling**) resembles weighting. Methods such as SMOTE (Chawla and others, 2002) create synthetic rare cases.

Rules: resample **only the training data**, and report results on data with the real proportions. Reweighted or resampled models output probabilities that are too high for the rare class, so recalibrate if you need the probability itself.

## Reading the three rows

The plain model catches 14% of rare cases with 73% of its alarms right. Weighting catches 85%, but only 9% of alarms are right: eleven false alarms for each real case. Lowering the threshold to 0.1 sits between, at 54% and 27%.

## Choose by cost

If a missed fraud costs 100 times a false alarm, act whenever the probability passes about 1/101 ([[Expected Utility and Risk]]).

## Practise

<details><summary>Why is oversampling before splitting a mistake?</summary>
Copies of the same case land in both training and test.
</details>

## Key terms

* **Class imbalance:** one class far rarer than another.
* **SMOTE:** synthesising rare examples between existing ones.
