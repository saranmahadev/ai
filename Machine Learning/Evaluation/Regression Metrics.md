For numeric predictions, choose the error measure that matches what a miss costs.

**You need:** [[Linear Regression in Practice]], [[Loss Functions]] and [[Describing Data]].

## The measures

| Measure | Formula | Note |
| --- | --- | --- |
| MAE | mean \|y − ŷ\| | typical miss |
| RMSE | √ mean (y − ŷ)² | large misses count more |
| R² | 1 − SSE/SST | compared with predicting the mean |
| MAPE | mean \|y − ŷ\|/\|y\| | breaks near zero |

```python
import numpy as np
y = np.array([100.0, 102, 98, 101, 99])
steady = y + np.array([4, -4, 4, -4, 4])
spiky = y + np.array([0, 0, 0, 0, 20])
for name, p in (("steady", steady), ("one big miss", spiky)):
    e = y - p
    print(f"{name:13} MAE {np.abs(e).mean():.1f}  RMSE {np.sqrt((e ** 2).mean()):.2f}  R² {1 - (e ** 2).sum() / ((y - y.mean()) ** 2).sum():.1f}")
```

```output
steady        MAE 4.0  RMSE 4.00  R² -7.0
one big miss  MAE 4.0  RMSE 8.94  R² -39.0
```

Same MAE, very different RMSE. R² is **negative** when the model is worse than guessing the mean. Here both are: the true values vary by only a point or two, so misses of 4 are large by comparison.

```bench
id: error-metrics
title: One outlier, three measures
fallback: Move one point and watch MAE, RMSE and R squared react.
```

## Reading the two rows

Both sets miss by 4 on average. When the error is concentrated in one big miss, RMSE rises from 4.00 to 8.94. Use RMSE if one large miss is worse than several small ones, and MAE if they are equivalent.

## What each one asks for

The best constant prediction under squared error is the mean; under absolute error, the median.

```python
data = np.array([1.0, 2, 3, 4, 90])
c = np.arange(0, 100, 0.5)
print(c[np.argmin([((data - v) ** 2).sum() for v in c])], c[np.argmin([np.abs(data - v).sum() for v in c])])
```

```output
20.0 3.0
```

## Practise

<details><summary>Errors of 3 dollars matter the same at any price. Which measure?</summary>
MAE.
</details>

## Key terms

* **R²:** share of variance explained relative to the mean.
