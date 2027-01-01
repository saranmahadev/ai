Two ways of reasoning from data. A **frequentist** treats the parameter as fixed and asks how methods behave over repeated samples. A **Bayesian** treats it as uncertain and updates a probability distribution over it.

**You need:** [[Bayes Theorem]], [[Maximum Likelihood]] and [[Confidence Intervals]].

## Updating a rate

Start with a **Beta(a, b)** prior over a success rate. After k successes and m failures the posterior is Beta(a + k, b + m): multiply prior by likelihood and the exponents simply add ([[Learning a Rate with a Beta Prior]]).

```bench
id: prior-posterior
title: Beliefs before and after the data
fallback: Set a prior and add data to see the posterior move and narrow.
```

## Which tool solves more?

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
rng = np.random.default_rng(0)
def posterior(mask):
    k, n = solved[mask].sum(), mask.sum()
    return rng.beta(1 + k, 1 + n - k, 200_000)

a, b = posterior(new), posterior(~new)
print("P(new is better)", round(float(np.mean(a > b)), 3))
print("95% credible interval for the gain", np.round(np.percentile(a - b, [2.5, 97.5]), 3))
```

```output
P(new is better) 0.729
95% credible interval for the gain [-0.064  0.122]
```

That sentence, "the probability that new is better", is what people usually want, and what a p-value does not give.

## The price

It depends on the prior. With much data the prior hardly matters; with little it matters a lot.

```python
for a0, b0 in ((1, 1), (20, 20), (80, 20)):
    for k, n in ((3, 3), (300, 500)):
        print(f"prior Beta({a0},{b0})  {k}/{n}  posterior mean {(a0 + k) / (a0 + b0 + n):.3f}")
```

```output
prior Beta(1,1)  3/3  posterior mean 0.800
prior Beta(1,1)  300/500  posterior mean 0.600
prior Beta(20,20)  3/3  posterior mean 0.535
prior Beta(20,20)  300/500  posterior mean 0.593
prior Beta(80,20)  3/3  posterior mean 0.806
prior Beta(80,20)  300/500  posterior mean 0.633
```

## Reading the priors

With a strong prior at 0.5, three successes out of three move the estimate only to 0.535. With 300 out of 500 all priors land near 0.6 to 0.63: enough data overrules the starting belief.

## Side by side

| | Frequentist | Bayesian |
| --- | --- | --- |
| parameter | fixed, unknown | has a distribution |
| interval | method covers the truth 95% of the time | 95% probability, given model and prior |
| needs | a sampling design | a prior |

Good practitioners use both. A credible interval is only as good as its model.

## Practise

<details><summary>Start at Beta(1, 1) and see one success. Posterior mean?</summary>
Beta(2, 1): 2/3.
</details>

## Key terms

* **Posterior:** belief about the parameter after the data.
* **Credible interval:** a range holding a stated posterior probability.
