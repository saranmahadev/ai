A shipped model meets a changing world. It must be served, watched and, when needed, replaced or rolled back.

**You need:** [[Distribution Shift]] and [[Precision, Recall and F1]].

## Ways to serve

* **Batch:** score everything on a schedule. Simplest.
* **Online:** answer requests as they come, within a time limit.
* **On device:** private and offline, with tight limits.

## Why a shipped model decays

The model is fixed on the day it was trained. Customers, prices and habits carry on changing. Monitoring is how you learn that the gap has grown too wide.

## Release carefully

**Shadow** mode runs the new model silently beside the old; a **canary** gets a small share of traffic; an **A/B test** compares outcomes. Keep a way back.

## What to watch

| Signal | Available |
| --- | --- |
| errors, latency, missing values | at once |
| input and prediction distributions | at once |
| accuracy | when true labels arrive |

```python
import numpy as np
rng = np.random.default_rng(0)
reference = rng.normal(50, 10, 5000)
edges = np.quantile(reference, np.linspace(0, 1, 11))[1:-1]
share = lambda v: np.bincount(np.searchsorted(edges, v), minlength=10) / len(v) + 1e-6

for week, shift in enumerate((0, 0.5, 2, 5, 10), 1):
    live = rng.normal(50 + shift, 10, 2000)
    psi = np.sum((share(live) - share(reference)) * np.log(share(live) / share(reference)))
    print(f"week {week}: shift {shift:4}  PSI {psi:.3f}  {'alert' if psi > 0.1 else ''}")
```

```output
week 1: shift    0  PSI 0.007
week 2: shift  0.5  PSI 0.011
week 3: shift    2  PSI 0.046
week 4: shift    5  PSI 0.264  alert
week 5: shift   10  PSI 0.979  alert
```

The threshold 0.1 is a common rule of thumb, not a law.

```bench
id: drift-monitor
title: Watch the inputs
fallback: Drift the incoming data and see which alarms fire before labels arrive.
```

## Reading the weeks

The index stays near zero in weeks 1 and 2, rises to 0.046 in week 3 and passes the alert level in week 4 at 0.264. It measures how different the inputs look, not whether answers are wrong, so an alert is a reason to check labels.

## Feedback loops

A model that decides what is seen also decides what is labelled: rejected applicants never show whether they would have repaid. Keep a small random sample to learn the truth.

## Record

Version the data, code and model together, and write down what the model is for and not for (a **model card**, Mitchell and others, [2018](https://arxiv.org/abs/1810.03993)).

## Practise

<details><summary>Inputs are stable but accuracy has fallen. What kind of change?</summary>
Concept drift.
</details>

## Key terms

* **Rollback:** returning to the previous version.
