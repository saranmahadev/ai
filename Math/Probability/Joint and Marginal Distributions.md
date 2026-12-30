The **joint distribution** of two variables gives the probability of each pair of values. Everything about them, separately and together, can be read from it.

**You need:** [[Conditional Probability]], [[Independence]] and [[Random Variables]].

## Margins and conditionals

| | rain | dry |
| --- | --- | --- |
| **cloudy** | 0.30 | 0.20 |
| **clear** | 0.05 | 0.45 |

* **Marginal:** add along a row or column to forget the other variable.
* **Conditional:** take one row or column and rescale it to total 1.
* **Independent:** every cell equals the product of its margins.

```python
import numpy as np
J = np.array([[0.30, 0.20], [0.05, 0.45]])
sky, weather = J.sum(axis=1), J.sum(axis=0)
print("sky", sky, "weather", weather)
print("weather given cloudy", J[0] / J[0].sum())
print(np.round(np.outer(sky, weather), 3))
```

```output
sky [0.5 0.5] weather [0.35 0.65]
weather given cloudy [0.6 0.4]
[[0.175 0.325]
 [0.175 0.325]]
```

## Reading the table

It rains on 0.30 of days that are cloudy and 0.05 of days that are clear. Given cloud, the chance of rain is 0.6, against 0.35 overall. Knowing the sky changes the forecast, so the two are not independent.

## Covariance and correlation

Cov(X, Y) = E[XY] − E[X] E[Y]. Positive when they tend to be large together. **Correlation** divides by both standard deviations, giving a number from −1 to 1.

```python
x = np.array([1.0, 0.0]); y = np.array([1.0, 0.0])    # cloudy = 1, rain = 1
Exy = sum(J[i, j] * x[i] * y[j] for i in range(2) for j in range(2))
cov = Exy - sky[0] * weather[0]
corr = cov / np.sqrt(sky[0] * sky[1] * weather[0] * weather[1])
print(round(float(cov), 4), round(float(corr), 4))
```

```output
0.125 0.5241
```

## Zero correlation is not independence

Correlation measures only straight-line association.

```python
v = np.array([-1.0, 0.0, 1.0])
w = v ** 2                       # w is fixed by v
print(float(np.mean(v * w) - v.mean() * w.mean()))
```

```output
0.0
```

## Continuous pairs

A joint density f(x, y) gives probability as volume; a marginal is found by integrating the other variable out.

## Why it matters

A generative model learns a joint distribution; a classifier learns only a conditional. With 30 yes/no variables a full table has about a billion cells, so models must assume structure.

## Practise

<details><summary>In the table, what is P(cloudy, given rain)?</summary>
0.30 / 0.35 ≈ 0.857.
</details>

## Key terms

* **Marginal:** one variable's own distribution.
* **Covariance:** how two variables vary together.
* **Correlation:** covariance scaled to between −1 and 1.
