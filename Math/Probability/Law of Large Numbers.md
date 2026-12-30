The average of many independent draws from the same distribution gets close to the expectation. This is why sampling works, and why a test set tells you something about the future.

**You need:** [[Expectation]], [[Variance and Standard Deviation]] and [[Independence]].

## A proof in three lines

Let the average of n draws be M. Then E[M] = μ and Var(M) = σ²/n. Chebyshev's inequality gives

$$P(|M - \mu| \ge \varepsilon) \le \frac{\sigma^2}{n\,\varepsilon^2} \to 0$$

This is the **weak law**, for finite variance. The **strong law** says more: with probability 1 the running average converges, provided the mean exists.

```bench
id: running-average
title: Watch an average settle
fallback: Run many trials and watch the running average approach the expected value.
```

**Try this**

1. Overlay several runs: they differ early and agree late.
2. Run only 20 trials a few times.

## It does not compensate

After ten heads, the coin does not owe you tails. The surplus is not repaid, only swamped. In fact the difference between heads and tails typically **grows** like √n while the fraction settles.

```python
import numpy as np
rng = np.random.default_rng(3)
flips = rng.integers(0, 2, size=1_000_000)
for n in (100, 10_000, 1_000_000):
    heads = int(flips[:n].sum())
    print(n, "fraction", round(heads / n, 4), "heads minus tails", 2 * heads - n)
```

```output
100 fraction 0.5 heads minus tails 0
10000 fraction 0.4988 heads minus tails -24
1000000 fraction 0.5003 heads minus tails 674
```

## Reading the coin run

The fraction of heads goes 0.5, 0.4988, 0.5003 while the gap between heads and tails grows to 674. Both are true: the gap grows, but far more slowly than the number of flips.

## When it fails

The **Cauchy** distribution has such heavy tails that it has no mean. Its running average never settles.

```python
draws = rng.standard_cauchy(1_000_000)
for n in (100, 10_000, 1_000_000):
    print(n, round(float(draws[:n].mean()), 3), "median", round(float(np.median(draws[:n])), 3))
```

```output
100 0.624 median 0.039
10000 -2.703 median -0.027
1000000 -0.697 median 0.002
```

It also needs the draws to be representative. A biased sample converges, confidently, to the wrong number.

## Practise

<details><summary>How many times more data halves the typical error of an average?</summary>
Four.
</details>

## Key terms

* **Law of large numbers:** sample averages approach the expectation.
* **Heavy tail:** extreme values likely enough to dominate averages.
