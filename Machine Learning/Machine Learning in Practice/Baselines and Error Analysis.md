Before anything clever, build something trivial. After a model exists, read its mistakes.

**You need:** [[Accuracy and the Confusion Matrix]], [[Regression Metrics]] and [[Bias in Data]].

## Baselines

The majority class, the average, "same as yesterday", or one hand-written rule. They catch bugs and set the bar.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
import numpy as np

data = load_breast_cancer()
X, y = data.data, (data.target == 0).astype(int)          # 1 = malignant
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)

majority = np.zeros_like(yte)
radius = list(data.feature_names).index("worst radius")
cut = max(np.unique(Xtr[:, radius]), key=lambda c: np.mean((Xtr[:, radius] > c) == ytr))
model = make_pipeline(StandardScaler(), LogisticRegression()).fit(Xtr, ytr)

for name, pred in (("majority class", majority), ("one-feature rule", Xte[:, radius] > cut), ("logistic regression", model.predict(Xte))):
    print(f"{name:20} accuracy {np.mean(pred == yte):.3f}")
```

```output
majority class       accuracy 0.626
one-feature rule     accuracy 0.924
logistic regression  accuracy 0.953
```

One measurement already gets most of the way. That is worth knowing before building anything larger.

## Reading the three scores

Saying "majority" is right 62.6% of the time, one hand-made rule 92.4% and logistic regression 95.3%. The fair claim for the model is three points over a one-line rule, not 95%.

## Read the errors

```python
pred = model.predict(Xte)
prob = model.predict_proba(Xte)[:, 1]
wrong = np.flatnonzero(pred != yte)
print(len(wrong), "mistakes")
for i in wrong:
    print(f"truth {yte[i]}  predicted probability {prob[i]:.2f}  worst radius {Xte[i, radius]:.1f}")
```

```output
8 mistakes
truth 0  predicted probability 0.60  worst radius 15.5
truth 0  predicted probability 0.62  worst radius 13.4
truth 1  predicted probability 0.10  worst radius 14.5
truth 1  predicted probability 0.03  worst radius 15.9
truth 1  predicted probability 0.13  worst radius 17.9
truth 0  predicted probability 0.54  worst radius 18.1
truth 1  predicted probability 0.45  worst radius 16.8
truth 0  predicted probability 0.50  worst radius 15.3
```

Group mistakes by kind and count them. Fix the largest group you can act on. Ask of each: is the label right, is information missing, is the case rare?

## Slices

```python
size = np.digitize(Xte[:, radius], np.quantile(Xtr[:, radius], [1 / 3, 2 / 3]))
for b, name in enumerate(("small", "medium", "large")):
    m = size == b
    print(f"{name:6} cases {m.sum():3}  accuracy {np.mean(pred[m] == yte[m]):.3f}")
```

```output
small  cases  56  accuracy 0.982
medium cases  58  accuracy 0.931
large  cases  57  accuracy 0.947
```

Errors cluster where the classes overlap.

## Practise

<details><summary>A model scores 96% and the majority class 95%. Impressed?</summary>
Not yet: it removes only a fifth of the errors.
</details>

## Key terms

* **Baseline:** the simple method to beat.
* **Error analysis:** categorising mistakes.
