A shop chain wants to know tomorrow's sales of 5,000 products in 200 branches. That's a million series, and many are only a few weeks old. The classical methods fit one small model to each. A network can learn **one** model from all of them.

**You need:** [[Sequence-to-Sequence Models]], [[Time-Series Forecasting]] and [[Overfitting in Statistics]].

## Strangers who behave alike

A new kind of yoghurt has 20 days of history. That isn't enough to find a weekly pattern, let alone a yearly one. But you've seen thousands of other yoghurts. They all sell better on Saturdays.

A model **for each** series can't know that. A **global** model is trained on pieces of all series, and brings what it learned from the others.

Here 300 short series follow the same kind of rule, each on its own scale:

```python
import numpy as np
rng = np.random.default_rng(0)
def series(n):
    level, weekend = rng.lognormal(2, 1), rng.uniform(0.2, 0.6)
    s = np.zeros(n)
    for t in range(n):
        s[t] = (0.5 * s[t - 1] if t else 0) + 0.5 + weekend * (t % 7 in (5, 6)) + rng.normal(0, 0.15)
    return level * s
data = [series(30) for _ in range(300)]                       # 23 days to learn from, 7 days to predict

def rows(s, scale, lags=7):
    z = s / scale
    return np.array([np.r_[z[t - lags:t], 1] for t in range(lags, len(z))]), z[lags:]
def fit(X, y): return np.linalg.solve(X.T @ X + 0.01 * np.eye(X.shape[1]), X.T @ y)
def roll(w, past, steps=7, lags=7):
    past = list(past)
    for _ in range(steps): past.append(float(np.r_[past[-lags:], 1] @ w))
    return np.array(past[-steps:])

scales = [s[:23].mean() for s in data]
pooled = [rows(s[:23], k) for s, k in zip(data, scales)]
w_all = fit(np.vstack([a for a, _ in pooled]), np.concatenate([b for _, b in pooled]))
err = {"same day last week": [], "a model for each series": [], "one model for all": []}
for s, k, (A, b) in zip(data, scales, pooled):
    past, true = s[:23] / k, s[23:] / k
    err["same day last week"].append(np.abs(past[-7:] - true).mean())
    err["a model for each series"].append(np.abs(roll(fit(A, b), past) - true).mean())
    err["one model for all"].append(np.abs(roll(w_all, past) - true).mean())
for name, e in err.items():
    print(f"{name:24} average error {np.mean(e):.3f}")
```

```output
same day last week       average error 0.165
a model for each series  average error 0.187
one model for all        average error 0.149
```

It's the same simple formula each time. Fitted to one series, it has 16 examples for 8 numbers, and does badly. Fitted to all of them, it has 4,800.

Two details make it work:

* **Scale.** Divide each series by its own level first. Otherwise one best-seller drowns out everything else. Multiply back at the end.
* **Cold start.** A product with no history can be forecast too, if you tell the model what it is: price, kind, season.

## What the network adds

With so many examples, a richer model than a straight line pays off. Networks for forecasting usually share three habits:

* They predict **the whole week at once**, and not day after day. Feeding its own guesses back in lets errors pile up.
* They take in what is **known in advance**: holidays, planned offers, prices.
* They give **quantiles** ([[Quantile Regression]]). Whoever orders stock needs to know the bad case, and not the average.

Any of the architectures you've met will do. One plain design made of ordinary layers, N-BEATS, beat the winner of a large competition by a few percent in [2019](https://arxiv.org/abs/1905.10437).

## Trained on everybody's series

The step after that is obvious: train on **all** kinds of series, from energy to web traffic, and use the model on a new one without training. Such **foundation models** for time series exist, and do surprisingly well at once ([TimesFM, 2023](https://arxiv.org/abs/2310.10688)). They're a strong first guess, when you have little data or no time.

But check them like any other. A series of numbers doesn't say what it is. The model can't know that your shop closes on Monday.

## When the simple methods win

| Situation | Take |
| --- | --- |
| one series, a few years of months | [[Exponential Smoothing]] or [[ARIMA]] |
| some hundreds of related series | boosted trees on past values, or a small network |
| tens of thousands of series | a global network |
| no history and no time | a foundation model, compared with "same as last week" |

Simple methods have embarrassed complicated ones in this field again and again. "Same day last week" must be in every comparison.

## Traps

* **Testing at one moment.** A single test week may be lucky. Move the cut through several months ([[Time-Series Data and Leakage]]).
* **The average hides.** A 10% error on average may be 3% on large products, and 200% on small ones.
* **Breaks.** A new competitor opens next door. No past knows that.

## Practise

<details><summary>Why does a global model need scaling, when a model for each series doesn't?</summary>
Within one series all numbers are of the same size. Across series, a product selling 10,000 would count a million times as much in the squared error as one selling 10.
</details>

<details><summary>A foundation model forecasts your sales better than your own model. What do you check?</summary>
Whether your series, or ones very like it, could have been in its training data. Test on dates after it was trained.
</details>

## Key terms

* **Global model:** one model trained on many series together.
* **Horizon:** how far ahead a forecast reaches.
* **Cold start:** forecasting something that has no history.
