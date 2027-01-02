"The delivery takes 30 minutes on average." So half of your customers wait longer than you said. They don't want to know the average. They want a time by which the food **will** be there, nine times out of ten. That is a **quantile**, and you can train a model to predict it.

**You need:** [[Linear Regression in Practice]], [[Loss Functions]] and [[Data Distributions and Outliers]].

## The loss decides what you get

Train with squared errors, and you get the **mean**. Train with absolute errors, and you get the **median**. Neither was stated anywhere. It follows from the price put on mistakes.

So to get the 90% point, change the price. Say being too **low** costs nine times as much as being too **high**:

| Error | Price per minute |
| --- | --- |
| actual is above the prediction | 0.9 |
| actual is below it | 0.1 |

With prices like these, it pays to aim high, until only one case in ten lies above. This is the **pinball loss**. For the 10% point, turn the prices round.

```python
import numpy as np
rng = np.random.default_rng(0)
minutes = 20 + rng.gamma(2.0, 5.0, 20_000)

def pinball(y, guess, q):
    d = y - guess
    return np.where(d > 0, q * d, (q - 1) * d).mean()

grid = np.arange(20, 80, 0.1)
for q in (0.1, 0.5, 0.9):
    best = grid[np.argmin([pinball(minutes, g, q) for g in grid])]
    print(f"cheapest guess for q = {q}: {best:.1f}   the {q:.0%} point of the data: {np.quantile(minutes, q):.1f}")
```

```output
cheapest guess for q = 0.1: 22.7   the 10% point of the data: 22.7
cheapest guess for q = 0.5: 28.4   the 50% point of the data: 28.4
cheapest guess for q = 0.9: 39.5   the 90% point of the data: 39.5
```

No one told the loss what a quantile is. It finds it by itself.

## Now with features

On long trips, more can go wrong. So not only the average grows with the distance, but the **spread** too:

```python
from sklearn.linear_model import QuantileRegressor
km = rng.uniform(1, 10, 1500)
time = 10 + 3 * km + km * rng.gamma(1.5, 1.0, 1500)
X = km[:, None]
models = {q: QuantileRegressor(quantile=q, alpha=0).fit(X[:1000], time[:1000]) for q in (0.1, 0.5, 0.9)}
print("  km    10%    50%    90%")
for d in (2, 5, 9):
    print(f"{d:4}", "".join(f"{models[q].predict([[d]])[0]:7.1f}" for q in models))
test = time[1000:]
print("share of new trips below each line:", [round(float((test < models[q].predict(X[1000:])).mean()), 2) for q in models])
```

```output
  km    10%    50%    90%
   2    16.7   18.7   22.5
   5    26.4   31.2   40.2
   9    39.3   47.9   63.9
share of new trips below each line: [0.1, 0.56, 0.9]
```

The fan opens: at 2 km, the slow trips take a few minutes more than the typical ones, and at 9 km much more. "Typical time plus 10 minutes" would promise too much on long trips, and too little on short ones.

The last line is the test that counts. About 10%, 50% and 90% of **new** trips should lie below the lines.

## Which quantile do you need?

Often the costs tell you. A baker earns 2 on a loaf that is sold, and loses 1 on one left over. Baking one too few costs 2, one too many costs 1. So the right amount is the 2 / (2 + 1) = 67% point of the demand. This is an old result, called the **newsvendor** rule. Fitting a line this way is due to [Koenker and Bassett (1978)](https://doi.org/10.2307/1913643). The average would be the wrong number to bake.

## What you gain besides

* **Strangers hardly matter.** A delivery of nine hours counts as "above the line", and not as nine hours. The median shrugs it off.
* **No shape is assumed.** The spread may be lopsided and may change.
* **Trees and networks** can do it as well: pass them the pinball loss.

## Where it goes wrong

* **Crossing lines.** Three separate models may say that the 90% point lies **below** the median. Sort the predictions, or train them together.
* **Extreme points.** The 99.9% point needs thousands of examples near the edge. With 500 it is a guess.
* **It can be off.** Whether really 90% lie below depends on the model being right. [[Conformal Prediction]] can correct the lines on fresh data, and then the share is guaranteed.

## Practise

<details><summary>A pharmacy must nearly never run out of a medicine, and storing it is cheap. Which quantile should it order?</summary>
A high one. If running out is 99 times as bad as one pack left over, the 99% point.
</details>

<details><summary>Your 90% line has 97% of new cases below it. Is that good?</summary>
It is too cautious: people are told to wait longer than needed. Aim for 90.
</details>

## Key terms

* **Quantile:** the value below which a given share of cases lies.
* **Pinball loss:** a loss that charges different prices for too low and too high.
* **Newsvendor rule:** the best quantile is set by the ratio of the two costs.
