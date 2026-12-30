When rows have a time order, neighbouring rows resemble each other and the future must not inform the past.

**You need:** [[Train, Validation and Test Sets]] and [[Feature Engineering]].

## The weather picture

Guessing Tuesday's temperature is easy if you are told Monday's and Wednesday's. A forecaster never has Wednesday's.

## A random split cheats

A random walk, predicted by memorising the nearest time seen in training.

```python
import numpy as np
rng = np.random.default_rng(0)
y = np.cumsum(rng.normal(size=1000))
time = np.arange(1000)

def error(train, test):
    nearest = train[np.argmin(np.abs(time[test][:, None] - time[train]), axis=1)]
    return float(np.mean(np.abs(y[test] - y[nearest])))

shuffled = rng.permutation(1000)
print("random split:", round(error(shuffled[:800], shuffled[800:]), 2))
print("past → future:", round(error(time[:800], time[800:]), 2))
```

```output
random split: 0.75
past → future: 7.23
```

With a random split the model sees the day before and after each test day. In use, it never will.

## Walk forward

![Successive splits, each training on an earlier period and testing on the next.](_figures/walk.svg)

Train up to a date, test the next stretch, move on, and average.

```python
for end in (400, 600, 800):
    print(f"train 0..{end - 1}, test {end}..{end + 199}: error {error(time[:end], time[end:end + 200]):.2f}")
```

```output
train 0..399, test 400..599: error 5.20
train 0..599, test 600..799: error 2.29
train 0..799, test 800..999: error 7.23
```

## Features must look backwards

```python
sales = np.array([10, 12, 11, 15, 18, 17])
past = [float(np.mean(sales[max(0, i - 3):i])) if i else None for i in range(6)]
print(past)
```

```output
[None, 10.0, 11.0, 11.0, 12.666666666666666, 14.666666666666666]
```

Each value uses only earlier days. A centred average would include today, the answer.

## Reading the folds

The errors are 5.20, 2.29 and 7.23: one method, very different periods. A single split would have reported one of these by luck. Report the average and the spread.

## Baselines

Compare with "tomorrow equals today" and "same as last week". Many elaborate forecasts do not beat them.

## Other leaks

Scaling with statistics of the whole series; values revised after the fact; and rows stamped with when they were updated rather than when they were known. Where neighbours overlap, leave a **gap** between training and test.

## Practise

<details><summary>Predicting tomorrow's demand: may you use tomorrow's weather?</summary>
Only the forecast that was available today.
</details>

## Key terms

* **Walk-forward validation:** repeated train-on-past, test-on-next.
* **Lag feature:** an earlier value used as an input.
