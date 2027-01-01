A continuous variable can take any value in a range, so single values have probability zero. A **density** describes it: probability is the **area** under the density over an interval.

**You need:** [[Random Variables]], [[Integrals]] and [[Exponential and Logarithmic Functions]].

## Density, not probability

$$P(a \le X \le b) = \int_a^b f(x)\,dx, \qquad \int_{-\infty}^{\infty} f(x)\,dx = 1$$

A density can exceed 1: uniform on an interval of width 0.5 has height 2. The cumulative distribution F is its integral, and f = F′.

```bench
id: area-probability
title: Probability as area under a curve
fallback: Choose a density and an interval and read the probability as the area between the ends.
```

**Try this**

1. Narrow the interval to nothing.
2. Shrink σ and watch the peak rise above what a probability could be.

## Why a single value has probability zero

Ask for a height of exactly 170.000000... cm, with endless zeros. No one has it. Probability belongs to ranges, and the density says how thickly it is spread around each value.

## Three densities

| Name | Density | Mean | Variance |
| --- | --- | --- | --- |
| uniform on a to b | 1/(b − a) | (a + b)/2 | (b − a)²/12 |
| exponential, rate λ | λe^(−λx) for x ≥ 0 | 1/λ | 1/λ² |
| normal(μ, σ²) | see below | μ | σ² |

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\, e^{-(x-\mu)^2/(2\sigma^2)}$$

## The normal

Subtract the mean and divide by σ to get a **z-score**, which is standard normal. The area below z is written Φ(z).

```python
from math import erf, sqrt, exp
Phi = lambda z: 0.5 * (1 + erf(z / sqrt(2)))

for k in (1, 2, 3):
    print(k, round(Phi(k) - Phi(-k), 4))
print("taller than 190:", round(1 - Phi((190 - 170) / 10), 4))
```

```output
1 0.6827
2 0.9545
3 0.9973
taller than 190: 0.0228
```

## The exponential forgets

P(X > t) = e^(−λt), so P(X > s + t, given X > s) = P(X > t). Having waited already changes nothing. It fits some arrival times and not, say, the life of a part that wears.

## Changing variable

If Y = g(X), densities do not simply move: they are stretched by the derivative ([[Changing Variables in a Density]]). With U uniform on 0 to 1, X = −ln(U)/λ has the exponential distribution. This is **inverse transform sampling** ([[Sampling and Monte Carlo]]).

## Practise

<details><summary>Scores have mean 100 and standard deviation 15. What is the z-score of 130?</summary>
2.
</details>

## Key terms

* **Density:** probability per unit of length.
* **z-score:** distance from the mean in standard deviations.
