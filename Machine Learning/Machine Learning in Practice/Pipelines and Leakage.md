**Leakage** is information in training that will not be there in use. A **pipeline** packages every preparation step with the model, so each is learned from training rows only.

**You need:** [[The ML Workflow]], [[Cross-Validation]] and [[The Curse of Dimensionality]].

## Noise that looks like signal

```python
import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(0)
X, y = rng.normal(size=(100, 5000)), rng.integers(0, 2, 100)      # nothing to learn

chosen = SelectKBest(f_classif, k=20).fit_transform(X, y)          # uses all labels
print("select, then cross-validate:", cross_val_score(LogisticRegression(), chosen, y, cv=5).mean().round(2))

pipe = make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression())
print("selection inside the pipeline:", cross_val_score(pipe, X, y, cv=5).mean().round(2))
```

```output
select, then cross-validate: 0.85
selection inside the pipeline: 0.48
```

```bench
id: leak-demo
title: Find signal in pure noise
fallback: Select features before or after splitting and watch accuracy on random data.
```

## Why a pipeline fixes it

When preparation is part of the model, cross-validation repeats it inside every split automatically. You no longer have to remember which steps saw which rows.

## A checklist

| Leak | Example |
| --- | --- |
| preprocessing on all data | scaling, imputing, selecting before the split |
| feature from the future | a field filled in after the outcome |
| duplicates across the split | the same image twice |
| shared entity | one patient in train and test |
| tuning on test | choosing by test score |

**A result that is too good is a bug until proven otherwise.** Check the most important feature: could you really know it in time?

## Serving

The same pipeline object should run in production, so that features are computed one way only.

## Practise

<details><summary>Is filling blanks with the whole table's median a leak?</summary>
Yes, a small one: test rows influence training.
</details>

## Key terms

* **Pipeline:** preparation and model fitted as one unit.
