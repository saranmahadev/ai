An **estimator** is a rule that turns data into a guess about an unknown quantity. It is itself random, so we judge it by how its guesses are spread around the truth.

**You need:** [[Sampling and Bias]], [[Expectation]] and [[Variance and Standard Deviation]].

## Bias and variance

* **Bias:** average guess minus the truth.
* **Variance:** how much guesses differ between samples.

The mean squared error splits exactly. Write m for the average guess:

$$E[(\hat\theta - \theta)^2] = E[(\hat\theta - m)^2] + (m - \theta)^2 = \text{variance} + \text{bias}^2$$

The cross term vanishes because the average of (guess − m) is zero.

## The archer

Bias is arrows landing consistently left of the centre; variance is arrows scattered all round. An archer can have either, both or neither, and a slightly biased but tight group may score better than an unbiased wild one.

## Why divide by n − 1

Deviations are measured from the sample mean, which sits closer to the data than the true mean does, so they come out too small. On average, dividing by n gives (n − 1)/n of the true variance.

```python
import numpy as np
rng = np.random.default_rng(0)
samples = rng.normal(0, 2, size=(200_000, 5))        # true variance 4
for ddof, name in ((0, "divide by n  "), (1, "divide by n-1"), (-1, "divide by n+1")):
    v = samples.var(axis=1, ddof=ddof)
    print(name, "average", round(float(v.mean()), 3), " squared error", round(float(np.mean((v - 4) ** 2)), 3))
```

```output
divide by n   average 3.207  squared error 5.802
divide by n-1 average 4.009  squared error 8.083
divide by n+1 average 2.672  squared error 5.355
```

The unbiased version does **not** have the smallest error. A little bias can buy a larger cut in variance.

## Shrinkage

The same trade, on purpose: pull an estimate from little data towards a sensible overall value.

```python
true_rate = rng.beta(20, 20, size=50_000)            # many agents' real solve rates
solved = rng.binomial(8, true_rate)                  # only 8 tickets each
raw = solved / 8
shrunk = (solved + 20) / (8 + 40)
print(round(float(np.mean((raw - true_rate) ** 2)), 4), round(float(np.mean((shrunk - true_rate) ** 2)), 4))
```

```output
0.0304 0.005
```

Regularisation in machine learning is this idea at scale.

## Consistency

An estimator is **consistent** if it closes in on the truth as data grows.

## Practise

<details><summary>A broken scale always reads exactly 2 kg high. Bias and variance?</summary>
Bias 2 kg, variance zero.
</details>

## Key terms

* **Bias of an estimator:** its average error.
* **Shrinkage:** pulling noisy estimates towards a common value.
