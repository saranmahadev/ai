Fraud, faults and errors are rare and often new. With few labelled examples, model what is **normal** and flag what is unlikely.

**You need:** [[Gaussian Mixtures and EM]], [[Data Distributions and Outliers]] and [[Covariance and Correlation]].

## Unusual together

In a table of people, 190 cm is not strange and 50 kg is not strange, but both at once is. Checking columns one at a time misses it.

## Distance that knows the shape

Height and weight move together. A tall, light person is unusual even if each number alone is ordinary. The **Mahalanobis distance** accounts for this, with the [[Covariance Matrices|covariance matrix]] Σ:

$$d(x)^2 = (x-\mu)^{\mathsf T}\Sigma^{-1}(x-\mu)$$

```python
import numpy as np
rng = np.random.default_rng(0)
cov = np.array([[81.0, 72], [72, 100]])                  # height (cm), weight (kg)
X = rng.multivariate_normal([170, 70], cov, 2000)
mu, S = X.mean(axis=0), np.cov(X.T)

def per_column(x):   return float(np.abs((x - mu) / X.std(axis=0)).max())
def mahalanobis(x):  return float(np.sqrt((x - mu) @ np.linalg.solve(S, x - mu)))

for name, p in (("tall and heavy", np.array([185.0, 87])), ("tall and light", np.array([185.0, 55]))):
    print(f"{name:15} largest z-score {per_column(p):.1f}   Mahalanobis {mahalanobis(p):.1f}")
```

```output
tall and heavy  largest z-score 1.7   Mahalanobis 1.7
tall and light  largest z-score 1.7   Mahalanobis 5.0
```

## The threshold is a choice

```python
scores = np.array([mahalanobis(x) for x in X])
for t in (2, 3, 4):
    print(f"threshold {t}: flags {np.mean(scores > t):.2%} of normal data")
```

```output
threshold 2: flags 13.75% of normal data
threshold 3: flags 0.75% of normal data
threshold 4: flags 0.00% of normal data
```

A small rate on millions of records is still many alarms.

```bench
id: anomaly-detection
title: What counts as unusual?
fallback: Move the threshold and compare which points are flagged.
```

## Other methods

* **Isolation forest** ([Liu and others, 2008](https://doi.org/10.1109/ICDM.2008.17)): anomalies need few random splits to isolate.
* **Density and neighbours:** far from the nearest points.
* **Reconstruction:** a model trained on normal data rebuilds the unusual badly.

## Evaluate with care

Use precision among the top flagged cases, since labels are scarce. Normal behaviour drifts, so refit.

## Practise

<details><summary>Why is training on data full of anomalies a problem?</summary>
The model learns them as normal.
</details>

## Key terms

* **Novelty detection:** flagging what differs from clean training data.
