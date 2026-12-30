A whole project on real data: the **Wisconsin Diagnostic Breast Cancer** set, 569 cases described by 30 measurements of cell nuclei, included with scikit-learn. This is a learning exercise, not a medical tool.

**You need:** [[The ML Workflow]], [[Pipelines and Leakage]], [[Feature Engineering]], [[Scaling and Normalisation]] and [[Random Forests]].

## 1. Frame

Predict whether a tumour is malignant. A missed cancer is far worse than a false alarm, so: **catch at least 98% of malignant cases**, then keep false alarms low.

## Why this threshold rule

The two errors are not equal, so "most accurate" is the wrong goal. Writing the requirement as a number before modelling stops you adjusting it afterwards to suit the result.

## 2. Look, then lock the test set away

```python
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_predict, cross_val_score

data = load_breast_cancer()
X, y = data.data, (data.target == 0).astype(int)
print(X.shape, "malignant:", y.sum(), f"({y.mean():.0%})")
print("missing values:", int(np.isnan(X).sum()))
print("feature scales from", float(X.max(axis=0).min().round(2)), "to", float(X.max(axis=0).max().round()))
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)
```

```output
(569, 30) malignant: 212 (37%)
missing values: 0
feature scales from 0.03 to 4254.0
```

Scales differ enormously, so models that use distances or penalties need scaling.

## 3. Baseline and candidates

```python
from sklearn.dummy import DummyClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier

cv = StratifiedKFold(5, shuffle=True, random_state=0)
models = {
    "majority class": DummyClassifier(),
    "kNN, unscaled": KNeighborsClassifier(),
    "kNN, scaled": make_pipeline(StandardScaler(), KNeighborsClassifier()),
    "random forest": RandomForestClassifier(random_state=0),
    "logistic": make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000)),
}
for name, m in models.items():
    s = cross_val_score(m, Xtr, ytr, cv=cv, scoring="roc_auc")
    print(f"{name:15} AUC {s.mean():.3f} ± {s.std():.3f}")
```

```output
majority class  AUC 0.500 ± 0.000
kNN, unscaled   AUC 0.959 ± 0.019
kNN, scaled     AUC 0.984 ± 0.007
random forest   AUC 0.991 ± 0.006
logistic        AUC 0.993 ± 0.006
```

Logistic regression is at the top and is the simplest to explain. We take it.

## 4. Choose the threshold, still on training data

```python
model = models["logistic"]
p = cross_val_predict(model, Xtr, ytr, cv=cv, method="predict_proba")[:, 1]
threshold = max(t for t in np.arange(0.01, 0.99, 0.01) if np.mean(p[ytr == 1] >= t) >= 0.98)
print("threshold", round(float(threshold), 2), f" recall {np.mean(p[ytr == 1] >= threshold):.3f}  false alarms {np.mean(p[ytr == 0] >= threshold):.3f}")
```

```output
threshold 0.09  recall 0.981  false alarms 0.105
```

## 5. Open the test set, once

```python
model.fit(Xtr, ytr)
pred = model.predict_proba(Xte)[:, 1] >= threshold
tp, fn = int(np.sum(pred & (yte == 1))), int(np.sum(~pred & (yte == 1)))
fp = int(np.sum(pred & (yte == 0)))
print(f"caught {tp}  missed {fn}  false alarms {fp} of {int((yte == 0).sum())}")

positives = int((yte == 1).sum())
print("recall", round(tp / positives, 3), " bootstrap resamples all equal:", bool(pred[yte == 1].all()))
if fn == 0:
    print(f"95% lower bound on true recall: {0.05 ** (1 / positives):.3f}")
```

```output
caught 53  missed 0  false alarms 12 of 90
recall 1.0  bootstrap resamples all equal: True
95% lower bound on true recall: 0.945
```

## 6. Report honestly

A perfect score on 53 malignant cases does not mean the model never misses. Resampling cannot show this, since every resample is perfect too. The direct argument does: a model whose true recall were 94.5% would still catch all 53 about one time in twenty. So the data **cannot show** that recall is at least 98%. The data come from one hospital, measured one way; nothing here shows it works elsewhere. Before any real use it would need much more data, testing at other sites, calibration, a clinician's review and monitoring.

## Your turn

Try boosted trees. Remove correlated features. Examine the missed cases. Make a calibration table.

## Practise

<details><summary>You see the test result, dislike it and change the threshold. What has happened?</summary>
The test set has become validation data; its score is no longer unbiased.
</details>

## Key terms

* **Model selection:** choosing among candidates without touching the test set.
