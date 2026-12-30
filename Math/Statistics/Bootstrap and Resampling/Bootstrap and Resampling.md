The **bootstrap** measures the uncertainty of almost any statistic by resampling your own data. No formula is needed. Bradley Efron introduced it in 1979.

**You need:** [[Confidence Intervals]] and [[Sampling and Monte Carlo]].

## The idea

We cannot draw new samples from the population, but the sample is our best picture of it. So draw from the sample, **with replacement**, the same number of items; compute the statistic; repeat thousands of times. The spread of those values estimates the standard error.

![An original sample of five numbers, and three resamples drawn from it with replacement, each with repeats and omissions, each giving its own median.](_figures/resampling.svg)

## The difference in medians

There is no neat formula for this. The bootstrap does not care.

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
a, b = minutes[new], minutes[~new]
rng = np.random.default_rng(0)
boot = np.array([np.median(rng.choice(a, len(a))) - np.median(rng.choice(b, len(b))) for _ in range(5000)])
print("observed", round(float(np.median(a) - np.median(b)), 2))
print("standard error", round(float(boot.std()), 2), "95% interval", np.round(np.percentile(boot, [2.5, 97.5]), 2))
```

```output
observed -1.97
standard error 1.42 95% interval [-5.04  0.73]
```

That is the **percentile interval**. Refinements such as BCa correct for skew and bias.

## Reading the interval

The observed difference in medians is −1.97 minutes, but the 95% interval runs from −5.04 to 0.73 and includes zero. The median alone does not yet show a speed-up.

## Check it against a formula

```python
means = np.array([rng.choice(a, len(a)).mean() for _ in range(5000)])
print(round(float(means.std()), 3), round(float(a.std(ddof=1) / np.sqrt(len(a))), 3))
```

```output
1.022 1.014
```

## Comparing two models

Resample the **test cases**, and score both models on the same resample: the pairing removes the difficulty they share. See [[Permutation Tests]] for the related test.

## Where it fails

* The sample must represent the population: resampling cannot repair bias.
* Dependent data (time series, several rows per user) must be resampled in blocks or by user.
* It is poor for extremes: a resample can never exceed the largest value seen.

## In AI

**Bagging** and random forests train each model on a bootstrap sample. Model comparisons on benchmarks increasingly report bootstrap intervals.

## Practise

<details><summary>What share of the original items appears in a typical resample?</summary>
About 63%, since (1 − 1/n)ⁿ tends to 0.37 missing.
</details>

## Key terms

* **Bootstrap:** resampling the data with replacement to estimate uncertainty.
* **Percentile interval:** the middle 95% of the resampled values.
