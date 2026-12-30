Features in different units have very different sizes. Methods that add or compare features then listen mostly to the biggest numbers. **Scaling** puts them on comparable footing.

**You need:** [[Missing Values and Cleaning]], [[Norms and Distance]] and [[Variance and Standard Deviation]].

## The units problem

Measure height in metres and income in rupees, and a difference of 1,000 in income outweighs any difference in height. Nothing about the world says income matters more; only the units do.

## The common scalers

| Scaler | Formula | Result |
| --- | --- | --- |
| standardise | (x − mean)/sd | mean 0, spread 1 |
| min–max | (x − min)/(max − min) | from 0 to 1; one outlier squashes the rest |
| robust | (x − median)/IQR | little affected by outliers |
| log | log x | tames long right tails |

## A ranking that flips

```python
import numpy as np
q, a, b = np.array([32, 60_000]), np.array([30, 50_000]), np.array([60, 52_000])   # age, income
sd = np.array([10, 20_000])
for name, f in (("raw", lambda v: v), ("scaled", lambda v: v / sd)):
    print(f"{name:7} distance to A {np.linalg.norm(f(q) - f(a)):9.3f}   to B {np.linalg.norm(f(q) - f(b)):9.3f}")
```

```output
raw     distance to A 10000.000   to B  8000.049
scaled  distance to A     0.539   to B     2.828
```

```bench
id: scale-features
title: What scaling does to nearest neighbours
fallback: Switch scaling on and off and watch which points count as nearest.
```

## Outliers

```python
x = np.array([1.0, 2, 3, 4, 100])
print("min-max ", np.round((x - x.min()) / (x.max() - x.min()), 2))
print("standard", np.round((x - x.mean()) / x.std(), 2))
q1, q3 = np.percentile(x, [25, 75])
print("robust  ", np.round((x - np.median(x)) / (q3 - q1), 2))
```

```output
min-max  [0.   0.01 0.02 0.03 1.  ]
standard [-0.54 -0.51 -0.49 -0.46  2.  ]
robust   [-1.  -0.5  0.   0.5 48.5]
```

## Fit on training data

The mean and spread are learned quantities. Compute them on the training set and apply the same numbers to validation, test and live data.

```python
train, new = np.array([10.0, 20, 30]), np.array([40.0])
print(np.round((new - train.mean()) / train.std(), 2))
```

```output
[2.45]
```

## Reading the three rows

With one value of 100 among 1 to 4, min-max squeezes the ordinary values into 0 to 0.03 and standardising bunches them near −0.5. Robust scaling keeps them evenly spread and leaves the outlier visibly far off at 48.5.

## Who needs it

Nearest neighbours, k-means, SVMs, regularised linear models and anything trained by gradient descent. Trees do not: a split at "income > 50,000" is the same split after rescaling.

## Practise

<details><summary>Should the target be scaled too?</summary>
It can help training; remember to undo the scaling on predictions.
</details>

## Key terms

* **Standardisation:** zero mean, unit spread.
