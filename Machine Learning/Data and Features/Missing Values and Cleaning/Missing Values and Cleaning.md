Real data has blanks, typos, duplicates and impossible values. Each fix is a decision that changes what a model learns, and the right one depends on **why** the problem exists.

**You need:** [[Datasets, Features and Labels]], [[Describing Data]] and [[Sampling and Bias]].

## Why is it missing?

| Kind | Meaning | Example | Consequence |
| --- | --- | --- | --- |
| completely at random | unrelated to anything | a sensor drops packets | dropping rows only loses data |
| at random | explained by columns you have | the young skip a question | can be filled using those columns |
| not at random | depends on the hidden value | high earners hide income | no filling method is safe |

The names are due to Donald Rubin (1976). The data alone usually cannot tell you which case you are in.

## What each fix does

```python
import numpy as np
rng = np.random.default_rng(0)
n = 100_000
age = rng.uniform(20, 65, n)
income = 20 + 0.8 * age + rng.normal(0, 8, n)

cases = {
    "completely at random": rng.random(n) < 0.3,
    "at random (by age)":   rng.random(n) < np.where(age < 35, 0.6, 0.1),
    "not at random":        rng.random(n) < np.where(income > 65, 0.6, 0.1),
}
print(f"true mean {income.mean():.1f}")
for name, missing in cases.items():
    seen = ~missing
    slope, intercept = np.polyfit(age[seen], income[seen], 1)
    filled = np.where(missing, intercept + slope * age, income)
    print(f"{name:22} drop rows {income[seen].mean():.1f}   fill from age {filled.mean():.1f}")
```

```output
true mean 54.0
completely at random   drop rows 54.1   fill from age 54.0
at random (by age)     drop rows 56.7   fill from age 54.0
not at random          drop rows 51.5   fill from age 53.0
```

Filling from age repairs the second case and cannot repair the third.

## Reading the three cases

The true mean is 54. Filling from age recovers it when age explains the gaps, but gives 53 when high values hide themselves. No method sees what was never recorded.

## Practical rules

* Fill with the **median** for skewed numbers, or a category "unknown".
* Add a column saying **whether it was missing**; the fact itself may predict.
* Compute every fill value from **training data only**.
* Filling a constant shrinks the spread and weakens correlations.

A walk through a dirty table: [[Cleaning a Messy Table]].

## Practise

<details><summary>Sicker patients are more often too unwell to fill in the form. Which case?</summary>
Not at random.
</details>

## Key terms

* **Imputation:** filling missing values.
* **Missing not at random:** missingness depends on the unseen value.
