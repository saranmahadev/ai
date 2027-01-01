What will we sell tomorrow? Yesterday matters most, last week a little, last year hardly at all. **Exponential smoothing** turns that common sense into one line of arithmetic, and it is surprisingly hard to beat.

**You need:** [[Time-Series Forecasting]].

## One line

Keep a single number, the **level**: your current idea of where things stand. When a new value arrives, move the level part of the way towards it:

$$\text{level} \leftarrow \alpha \cdot \text{new value} + (1 - \alpha)\cdot \text{level}$$

The forecast for tomorrow is the level.

The name comes from what this does to the past. Write it out, and today's value counts α, yesterday's α(1 − α), the day before α(1 − α)², and so on. Each day back counts for a fixed fraction less. Nothing is ever dropped at once, and you do not have to store any history.

## How quickly to change your mind

α is the only dial. Below is a noisy series whose real level jumps by 12 on day 120, perhaps because a competitor closed.

```python
import numpy as np
r = np.random.default_rng(3)
level = 50 + np.cumsum(r.normal(0, 0.5, 200))
y = level + r.normal(0, 2, 200)
y[120:] += 12                                                     # a sudden, lasting change

def smooth(y, alpha):
    s, forecasts = y[0], []
    for value in y:
        forecasts.append(s)                                       # made before seeing the value
        s = alpha * value + (1 - alpha) * s
    return np.array(forecasts)

for alpha in (0.05, 0.3, 0.5, 0.9, 1.0):
    error = np.abs(smooth(y, alpha) - y)
    print(f"alpha {alpha:.2f}: typical error {error[20:].mean():.1f}, in the 15 days after the jump {error[125:140].mean():.1f}")
```

```output
alpha 0.05: typical error 3.1, in the 15 days after the jump 8.5
alpha 0.30: typical error 2.0, in the 15 days after the jump 2.8
alpha 0.50: typical error 2.1, in the 15 days after the jump 2.5
alpha 0.90: typical error 2.4, in the 15 days after the jump 3.0
alpha 1.00: typical error 2.5, in the 15 days after the jump 3.2
```

* **Small α** is calm. It averages the noise away, and then takes weeks to notice that the world has changed.
* **Large α** is jumpy. At 1 the forecast is simply yesterday's value, noise included.

The best value is in between, and it says something about your series: if a large α wins, the level really moves about; if a small one wins, most of what you see is noise. Choose it by testing on the past, as here, always forecasting before looking.

## Adding a trend and a season

The plain version forecasts a flat line. Sales that grow, or ice cream that sells in summer, need more.

* **Holt's method** keeps a second number, the **slope**, smoothed in the same way, and adds it once per day ahead.
* **Holt–Winters** keeps one more number for each part of the cycle, such as seven for the days of the week.

```python
def holt(y, alpha=0.3, beta=0.1):
    level, slope = y[0], y[1] - y[0]
    for value in y[1:]:
        before = level
        level = alpha * value + (1 - alpha) * (level + slope)
        slope = beta * (level - before) + (1 - beta) * slope
    return level, slope

growing = 20 + 0.5 * np.arange(100) + r.normal(0, 2, 100)         # rises by 0.5 a day
level, slope = holt(growing)
for days in (1, 10, 60):
    print(f"{days:2} days ahead: flat {smooth(growing, 0.3)[-1]:.0f}   with slope {level + days * slope:.0f}   truth {20 + 0.5 * (99 + days):.0f}")
```

```output
 1 days ahead: flat 68   with slope 71   truth 70
10 days ahead: flat 68   with slope 76   truth 74
60 days ahead: flat 68   with slope 103   truth 100
```

The flat forecast falls further behind each day. The sloped one keeps up. It also carries a danger: no trend lasts for ever, and a slope followed for a year promises absurd numbers. Forecasters therefore often use a **damped** trend, which flattens out with distance, and in large comparisons it does well.

## Is something this simple any good?

Yes. In the [M4 competition](https://doi.org/10.1016/j.ijforecast.2019.04.014), which compared 61 methods on 100,000 real series, simple statistical methods beat the pure machine-learning entries, and the winner was a hybrid with exponential smoothing at its core. Later competitions with many related series were won by boosted trees, which can learn **across** series.

| Situation | Start with |
| --- | --- |
| one series, short history | exponential smoothing |
| thousands of related series, with prices and holidays | boosted trees on lagged values |
| anything at all | compare with "same as last week" |

## Where it fails

It knows only the series. It cannot know that tomorrow is a holiday or that the price will double. It also cannot see a turning point coming; it can only follow one, late. And it gives a single number: to say how far off it may be, use the spread of its past errors.

## Practise

<details><summary>With α = 0.2, how much does the value from three days ago count?</summary>
Today counts 0.2, and three days back 0.2 × 0.8³ ≈ 0.10.
</details>

<details><summary>Your best α turns out to be 0.98. What does that tell you?</summary>
Yesterday is the best guide and older values add nothing: the series behaves like a random walk. Do not expect to forecast far ahead.
</details>

## Key terms

* **Level:** the smoothed estimate of where a series stands now.
* **Smoothing factor (α):** how much a new value changes the level.
