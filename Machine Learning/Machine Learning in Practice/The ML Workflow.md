A project is a sequence of steps, and their **order** matters as much as the choices made in them.

**You need:** [[Train, Validation and Test Sets]], [[Cross-Validation]] and [[Hyperparameter Tuning]].

![Eight steps in order, from framing the question to monitoring, with the test set used only near the end.](_figures/workflow.svg)

## The steps

| Step | Question | Typical failure |
| --- | --- | --- |
| frame | what decision will the prediction change? | an accurate model nobody can act on |
| data | what exists at prediction time? | leakage |
| split | how will the model meet new cases? | random split of time data |
| baseline | what does trivial achieve? | celebrating a number that is no gain |
| model | what improves on it? | complexity first |
| evaluate | is it good enough, for every group? | one average number |
| deploy | how will it be fed the same features? | training and serving differ |
| monitor | is it still working? | silent decay |

## Why order matters

A decision taken late cannot repair one taken wrongly early. A perfect model of the wrong target is useless, and no tuning removes a leak built into the data.

## Frame first

"Predict churn" is not yet a task. "Each Monday, rank customers by the risk of cancelling within 30 days, so the team can call the top 50" fixes the label, the timing and the metric: precision among the top 50.

## Turn it into a metric

```python
import numpy as np
rng = np.random.default_rng(0)
churn = rng.random(2000) < 0.05
score = churn * 1.2 + rng.normal(0, 1, 2000)
top = np.argsort(-score)[:50]
print("base rate", churn.mean().round(3), " precision in top 50", churn[top].mean().round(2))
```

```output
base rate 0.055  precision in top 50 0.34
```

## Reading the metric

Only 5.5% of customers cancel. Among the 50 ranked highest, 34% do, six times the base rate. That is the figure the team can act on, far more than any accuracy.

## Look at the data

Read a few hundred rows. Plot distributions. Most surprises are visible before any model exists.

## It is a loop

Error analysis sends you back to the data far more often than to the algorithm.

## Practise

<details><summary>When may the test set be used?</summary>
Once, after every choice is made.
</details>

## Key terms

* **Framing:** turning a need into an input, a label and a metric.
