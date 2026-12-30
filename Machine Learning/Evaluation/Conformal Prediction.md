A model says "cat". How sure can you be? **Conformal prediction** turns any model's scores into a **set of answers that contains the truth a chosen share of the time**, such as 90%.

**You need:** [[Probability Calibration]] and [[Cross-Validation]].

## The recipe

1. Train any model.
2. Keep a **calibration set** it never saw.
3. For each calibration item, record how badly the model did on the **true** answer: here 1 − the probability it gave that class.
4. Take the value that 90% of those scores fall under, with a small correction for sample size.
5. For a new item, include **every** class whose score is under that value.

Confident items get one label. Doubtful ones get several.

## Run it

Three overlapping groups of points. The "model" scores a class by closeness to its centre.

```python
import numpy as np
rng = np.random.default_rng(0)
centres = np.array([[0, 0], [2.5, 0], [1.2, 2]])

def data(n):
    y = rng.integers(0, 3, n)
    return centres[y] + rng.normal(size=(n, 2)), y

def probs(X, sharp):
    z = -sharp * ((X[:, None] - centres) ** 2).sum(-1)
    z = np.exp(z - z.max(1, keepdims=True))
    return z / z.sum(1, keepdims=True)

for name, sharp in (("sensible model", 0.5), ("overconfident model", 3.0)):
    Xc, yc = data(1000)
    scores = 1 - probs(Xc, sharp)[np.arange(1000), yc]
    q = np.quantile(scores, np.ceil(1001 * 0.9) / 1000, method="higher")
    Xt, yt = data(20000)
    P = probs(Xt, sharp)
    sets = (1 - P) <= q
    covered = sets[np.arange(len(yt)), yt].mean()
    raw = P.max(1).mean()
    print(f"{name:19} says it is {raw:.0%} sure on average, is right {np.mean(P.argmax(1) == yt):.0%} | "
          f"conformal sets cover {covered:.1%}, average size {sets.sum(1).mean():.2f}")
```

```output
sensible model      says it is 81% sure on average, is right 81% | conformal sets cover 89.3%, average size 1.25
overconfident model says it is 97% sure on average, is right 81% | conformal sets cover 89.5%, average size 1.24
```

## Reading the runs

The overconfident model claims far more certainty than it earns ([[Probability Calibration]]). Conformal sets reach about 90% coverage **for both**, because the threshold is measured on data rather than taken from the model. A better model is rewarded with **smaller** sets.

## What the guarantee does and does not say

* It holds **on average** over items. It may be 97% for easy groups and 70% for a rare one. Calibrate each important group separately if that matters.
* It assumes new data are like the calibration data. After a shift, it no longer holds ([[Deployment and Monitoring]]).
* An empty or huge set is information: this item is unlike what the model knows.

For regression the score is the size of the error, and the result is an interval: prediction ± the chosen value. A readable introduction is [Angelopoulos and Bates](https://arxiv.org/abs/2107.07511).

## Using it

Act automatically when the set has one label; send the rest to a person.

## Practise

<details><summary>Why must the calibration set be new to the model?</summary>
On training data the model looks better than it is, so the threshold would be too strict and coverage too low.
</details>

<details><summary>Coverage is 90% overall but 60% for one group. Is the guarantee broken?</summary>
No. It is an average. You need calibration within that group.
</details>

## Key terms

* **Coverage:** the share of cases where the set contains the true answer.
