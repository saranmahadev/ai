Choose the parameter value under which the data you saw would have been most probable. This one principle produces most of the loss functions in machine learning.

**You need:** [[Estimation and Bias]], [[Discrete Distributions]], [[Logarithms]] and [[Derivatives]].

## The likelihood

The **likelihood** L(θ) is the probability of the observed data, viewed as a function of θ. For independent observations it is a product, so we maximise its logarithm, a sum.

For k successes in n trials with success chance p:

$$\log L = k \log p + (n-k)\log(1-p)$$

Set the derivative k/p − (n − k)/(1 − p) to zero: **p = k/n**.

```bench
id: likelihood-peak
title: Slide the parameter, watch the likelihood peak
fallback: Move the parameter and see the likelihood of the data rise to a peak at the observed share.
```

## The detective's rule

Given what was observed, ask which explanation would have made it least surprising. Seven heads in ten flips would be unremarkable for a coin with p = 0.7 and rather unusual for p = 0.3.

## For the ticket times

Model log-minutes as normal. Maximising the likelihood gives the mean of the logs, and the variance dividing by n.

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
x = np.log(minutes)

def log_likelihood(mu, s):
    return float(np.sum(-np.log(s * np.sqrt(2 * np.pi)) - (x - mu) ** 2 / (2 * s ** 2)))

mu, s = x.mean(), x.std()
print(round(float(mu), 3), round(float(s), 3))
for candidate in (mu - 0.1, mu, mu + 0.1):
    print(round(log_likelihood(candidate, s), 1))
```

```output
3.108 0.579
-355.2
-349.2
-355.2
```

## Where losses come from

| Assume | Negative log-likelihood is |
| --- | --- |
| Gaussian noise around a prediction | squared error |
| Laplace noise | absolute error |
| yes/no outcomes | binary cross-entropy |
| one of many classes | cross-entropy |

For the Gaussian: −log of exp(−(y − f)²/(2σ²)) is (y − f)²/(2σ²) plus a constant.

## Limits

With little data it overfits: three heads in three flips gives p = 1. A **prior** tempers this: maximising likelihood × prior is **MAP** estimation, and a Gaussian prior on weights is exactly weight decay.

## Practise

<details><summary>Why take logarithms?</summary>
Products become sums, tiny numbers stop underflowing, and the maximum stays in the same place.
</details>

## Key terms

* **Likelihood:** probability of the data as a function of the parameter.
* **MAP:** the most probable parameter given data and prior.
