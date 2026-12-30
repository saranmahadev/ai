Add up many independent random values and the result is close to a normal curve, whatever the shape of each one, as long as the variance is finite and none dominates. It explains the bell curve's ubiquity and gives the size of the error in an average.

**You need:** [[Law of Large Numbers]], [[Continuous Distributions]] and [[Variance and Standard Deviation]].

## The statement

For independent draws with mean μ and variance σ², the standardised average

$$Z_n = \frac{M_n - \mu}{\sigma/\sqrt{n}}$$

approaches a standard normal as n grows. So M is roughly normal with mean μ and standard deviation σ/√n (the **standard error**).

```bench
id: sample-means-bell
title: Averages turn into bell curves
fallback: Choose a source distribution and the sample size and watch the distribution of averages become a bell.
```

**Try this**

1. Pick the most lopsided source with n = 1, then 5, then 30.
2. Watch the width as n goes from 4 to 16.

## Check it

Exponential draws are very skewed. Compare the chance that a standardised mean exceeds 1.96 with the normal value of 0.025.

```python
import numpy as np
rng = np.random.default_rng(0)
for n in (1, 5, 30, 200):
    means = np.array([rng.exponential(1, size=(20_000, n)).mean(axis=1) for _ in range(5)]).ravel()
    z = (means - 1) * np.sqrt(n)
    print(n, "above 1.96:", round(float(np.mean(z > 1.96)), 4), " below -1.96:", round(float(np.mean(z < -1.96)), 4))
```

```output
1 above 1.96: 0.0524  below -1.96: 0.0
5 above 1.96: 0.0442  below -1.96: 0.0004
30 above 1.96: 0.0332  below -1.96: 0.0141
200 above 1.96: 0.0291  below -1.96: 0.0203
```

The approximation arrives gradually, and the tails last of all. "n = 30 is enough" is a rough habit, not a theorem.

## Why sums become bell shaped

A total near the middle can happen in many ways, a total at an extreme in very few: every draw would have to be extreme together. Counting the ways produces the bell.

## Error bars for a poll or a test set

A measured share p̂ from n independent cases has standard error √(p̂(1 − p̂)/n), and about 95% of the time the truth lies within 1.96 of them.

```python
for n in (100, 1000, 10000):
    print(n, "accuracy 0.90 ±", round(float(1.96 * np.sqrt(0.9 * 0.1 / n)), 4))
```

```output
100 accuracy 0.90 ± 0.0588
1000 accuracy 0.90 ± 0.0186
10000 accuracy 0.90 ± 0.0059
```

## Where it does not apply

Heavy tails with infinite variance, strongly dependent values, or one term that outweighs the rest. Financial returns are a standard warning.

## Practise

<details><summary>Why are measurement errors often close to normal?</summary>
Each is the sum of many small independent disturbances.
</details>

## Key terms

* **Central limit theorem:** sums of many independent values tend to a normal shape.
* **Standard error:** the standard deviation of an estimate.
