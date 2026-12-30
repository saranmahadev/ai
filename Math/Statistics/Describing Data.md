Before any model, look at the numbers. A few summaries say where data sits and how far it spreads, and choosing the wrong one can mislead badly.

**You need:** [[Sums and Products]], [[Expectation]] and [[Variance and Standard Deviation]].

## The data we will follow

A company tries a new support assistant. For each ticket we know whether it was **hard**, whether the **new** tool was used, the **minutes** taken and whether it was **solved**. The data is synthetic, with known truths: the new tool is about 14% faster and solves 5 points more.

```python
import numpy as np

def tickets(n=400, seed=7, randomised=True):
    rng = np.random.default_rng(seed)
    hard = rng.random(n) < 0.3
    chance_new = 0.5 if randomised else np.where(hard, 0.2, 0.8)
    new = rng.random(n) < chance_new
    minutes = np.exp(rng.normal(np.log(20) + 0.7 * hard - 0.15 * new, 0.5))
    solved = rng.random(n) < 0.70 - 0.25 * hard + 0.05 * new
    return hard, new, minutes, solved

hard, new, minutes, solved = tickets()
print(len(minutes), int(new.sum()), int(hard.sum()))
print(np.round(minutes[:6], 1))
```

```output
400 207 119
[ 6.1 16.6  8.1 29.1 20.7 23.4]
```

## Centre

* **Mean:** the total divided by the count.
* **Median:** the middle value.
* **Mode:** the most common value.

```python
print("mean", round(float(minutes.mean()), 1), " median", round(float(np.median(minutes)), 1))
with_outlier = np.append(minutes, 6000)          # one ticket left open over a weekend
print("mean", round(float(with_outlier.mean()), 1), " median", round(float(np.median(with_outlier)), 1))
```

```output
mean 26.7  median 22.0
mean 41.5  median 22.0
```

One bad record moves the mean a long way and the median hardly at all.

```bench
id: drag-summary
title: Move a point, watch the summary
fallback: Drag one data point far away and compare how the mean and median respond.
```

## Which centre to report

Nine people earn modest salaries and a tenth earns a fortune. The mean describes nobody; the median describes the person in the middle. Report the median when a few extreme values can dominate.

## Spread

* **Standard deviation:** typical distance from the mean.
* **Quartiles:** the values a quarter and three quarters of the way up; their gap is the **interquartile range**.
* **Percentiles** describe the tail. Services are judged by the 95th, because users remember the slow ones.

```python
q1, q2, q3, p95 = np.percentile(minutes, [25, 50, 75, 95])
print(round(float(minutes.std(ddof=1)), 1), round(float(q1), 1), round(float(q3), 1), round(float(p95), 1))
```

```output
18.0 15.2 32.1 62.4
```

## Always split

```python
for name, mask in (("easy", ~hard), ("hard", hard)):
    print(name, int(mask.sum()), "median", round(float(np.median(minutes[mask])), 1), "solved", round(float(solved[mask].mean()), 2))
```

```output
easy 281 median 18.2 solved 0.72
hard 119 median 34.1 solved 0.51
```

A single average over unlike groups describes neither.

## Practise

<details><summary>Incomes in a town: mean or median for the typical person?</summary>
Median. A few very high incomes pull the mean up.
</details>

## Key terms

* **Median:** the middle value.
* **Interquartile range:** the spread of the middle half.
* **Percentile:** the value below which a given share falls.
