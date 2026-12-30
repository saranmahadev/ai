A **time series** is a quantity measured over time. Forecasting uses its past to predict its future, and says how far off it may be.

**You need:** [[Time-Series Data and Leakage]] and [[Linear Regression in Practice]].

## Parts of a series

**Trend**, **seasonality** (a repeating cycle) and what is left over.

```python
import numpy as np
rng = np.random.default_rng(0)
t = np.arange(7 * 104)                                   # two years of days
week = np.array([0, 0, 1, 2, 6, 12, 8])
y = 100 + 0.05 * t + week[t % 7] + rng.normal(0, 3, len(t))
train, test = slice(0, 700), slice(700, 728)
```

## Separate what repeats from what drifts

Sales rise over months and also peak every Saturday. Describe each, and what is left is the part nobody could have known.

## Baselines first

```python
mae = lambda p: float(np.mean(np.abs(y[test] - p)))
print("last value     ", round(mae(np.full(28, y[699])), 2))
print("same day, week before", round(mae(y[700 - 7:700][np.arange(28) % 7]), 2))
```

```output
last value      4.43
same day, week before 3.54
```

## A model with trend and season

```python
def design(t):
    return np.column_stack([t, *[(t % 7 == d).astype(float) for d in range(7)]])

w = np.linalg.lstsq(design(t[train]), y[train], rcond=None)[0]
forecast = design(t[test]) @ w
print("regression     ", round(mae(forecast), 2), " daily trend", round(float(w[0]), 3))
```

```output
regression      2.14  daily trend 0.05
```

It recovers the pattern; what remains is noise nothing could predict.

## Reading the errors

Repeating yesterday misses by 4.43, the same day last week by 3.54, which shows a weekly cycle, and the trend-and-season model by 2.14. Each step explains something the one before could not.

## Say how sure

```python
spread = np.std(y[train] - design(t[train]) @ w)
inside = np.mean(np.abs(y[test] - forecast) < 1.96 * spread)
print(f"± {1.96 * spread:.1f} holds {inside:.0%} of the 28 days")
```

```output
± 5.8 holds 93% of the 28 days
```

## Other methods

**Exponential smoothing** and **ARIMA** are classic and strong. Boosted trees on lag features do well with many related series. Neural forecasters help when there is a great deal of data.

## Cautions

Evaluate by walking forward. A trend does not continue for ever, and a pandemic is not in last year's data. Far horizons are much less certain than near ones.

## Sources

* Rob Hyndman and George Athanasopoulos, [Forecasting: Principles and Practice](https://otexts.com/fpp3/), free online.

## Practise

<details><summary>Why compare with "same day last week"?</summary>
It already captures the weekly cycle at no cost.
</details>

## Key terms

* **Seasonality:** a pattern that repeats at a fixed period.
