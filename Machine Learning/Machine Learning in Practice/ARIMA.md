**ARIMA** forecasts a series from its own recent past: from its last values and from its last surprises. The name lists three simple ideas, and the middle one is the key to using it.

**You need:** [[Exponential Smoothing]] and [[Covariance and Correlation]].

## AR: tomorrow resembles today

If it is unusually warm today, it will probably be warm tomorrow, a little less so. An **autoregressive** model is a linear regression in which the inputs are the series' own earlier values:

$$y_t = c + \varphi\, y_{t-1} + \text{surprise}_t$$

With φ = 0.7, seven tenths of today's deviation from normal is left tomorrow, half of it the day after, and soon nothing. The forecast returns to the average.

That is right for temperature. For a share price it is nonsense: a price has no "normal" to return to.

## I: work with the changes

So before fitting anything, ask whether the series has a stable average at all. If it wanders, do not model its **values**. Model its **changes** from one step to the next, then add them back up. Taking differences once is the **I**, for "integrated".

```python
import numpy as np
r = np.random.default_rng(0)
change = np.zeros(600)
for t in range(1, 600):
    change[t] = 0.7 * change[t - 1] + r.normal()                 # changes that echo the last change
y = np.cumsum(change + 0.2)                                      # the series is their running total

def fit_ar(z):
    """Regress each value on the one before it: returns constant and phi."""
    A = np.column_stack([np.ones(len(z) - 1), z[:-1]])
    return np.linalg.lstsq(A, z[1:], rcond=None)[0]

train = y[:500]
print("fitted to the values:  phi = %.3f" % fit_ar(train)[1])
print("fitted to the changes: phi = %.3f" % fit_ar(np.diff(train))[1])
```

```output
fitted to the values:  phi = 0.994
fitted to the changes: phi = 0.680
```

Fitted to the values, φ is almost exactly 1. That is the sign to look for. It says "tomorrow is today, plus something", and the interesting part, the something, has been missed. Fitted to the changes, it finds 0.68, close to the 0.7 that was built in.

Does it forecast better?

```python
c, phi = fit_ar(np.diff(train))
errors = {"same as today": [], "differenced AR": []}
for t in range(500, 595):
    last, step = y[t - 1], y[t - 1] - y[t - 2]
    guess = last
    for _ in range(5):                                            # five steps ahead
        step = c + phi * step
        guess += step
    errors["same as today"].append(abs(last - y[t + 4]))
    errors["differenced AR"].append(abs(guess - y[t + 4]))
for name, e in errors.items():
    print(f"{name:15} typical error 5 steps ahead: {np.mean(e):.1f}")
```

```output
same as today   typical error 5 steps ahead: 3.9
differenced AR  typical error 5 steps ahead: 3.5
```

Every forecast was made using only what came before it. The gain is real and modest, as it usually is.

## MA: learn from the last surprise

The **moving average** part looks at how wrong the last forecast was. Suppose a storm closes shops for a day. Sales are far below forecast, and the next day people come to buy what they missed. The *surprise* tells you something about tomorrow that the value alone does not. An MA term adds a share of the last surprise to the next forecast.

(It has nothing to do with the moving average that smooths a chart. The names collided long ago.)

[[Exponential Smoothing]] turns out to be a special case: one difference and one MA term.

## Choosing the three numbers

A model is written ARIMA(p, d, q): p past values, d differences, q past surprises. In practice:

1. **Plot it.** Does it wander or climb? Then d = 1. Two differences are rarely needed.
2. Let software try small values of p and q and compare them with a score that punishes extra terms.
3. **Look at the leftover errors.** If they still show a pattern, the model has missed it. If they look like noise, stop.
4. Compare with "same as last week" on a stretch of the past you held back.

For a yearly or weekly cycle, seasonal ARIMA takes the difference from the same point in the last cycle.

## When to use it, and when not

It shines on a single, fairly long series with short-term echoes, and it gives honest-looking ranges around its forecasts. Box and Jenkins made it the standard method in 1970.

* **Do not use it far ahead.** After a few steps it only says "the average" or "a straight line".
* **It is linear.** It cannot learn that a heatwave raises sales only above 30 °C.
* **It breaks when the world changes.** Its numbers describe the past it was fitted to.
* **Many series at once** are better served by one model trained across all of them.

The free textbook [Forecasting: Principles and Practice](https://otexts.com/fpp3/) covers all this with real data.

## Practise

<details><summary>You fit AR to monthly prices and get φ = 0.999. What should you do?</summary>
Take differences. The series has no stable average, and the model is only saying "same as last month".
</details>

<details><summary>With φ = 0.5, how much of today's unusual value is left in the forecast three days ahead?</summary>
0.5³ = 12.5%.
</details>

## Key terms

* **Autoregressive:** predicted from its own earlier values.
* **Differencing:** replacing a series by its changes.
* **Stationary:** having the same average and spread at all times.
