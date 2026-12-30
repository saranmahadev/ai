Irrelevant inputs cost money to collect, slow models down and give them more ways to fool themselves. **Feature selection** keeps the ones that help.

**You need:** [[Feature Engineering]], [[Covariance and Correlation]] and [[Train, Validation and Test Sets]].

## Three families

| Family | How | Weakness |
| --- | --- | --- |
| filter | score each feature alone | misses features useful only together |
| wrapper | try subsets with the model | expensive, can overfit the validation set |
| embedded | the model selects while training, as L1 does ([[Ridge and Lasso]]) | tied to that model |

## Where filters fail

y depends on whether x₁ and x₂ have the same sign. Each alone tells nothing.

```python
import numpy as np
rng = np.random.default_rng(0)
X = rng.normal(size=(1000, 3))
y = (X[:, 0] * X[:, 1] > 0).astype(float)
print([round(abs(float(np.corrcoef(X[:, j], y)[0, 1])), 2) for j in range(3)])
print("product:", round(float(np.corrcoef(X[:, 0] * X[:, 1], y)[0, 1]), 2))
```

```output
[0.03, 0.12, 0.05]
product: 0.65
```

## The selection trap

100 examples, 10,000 features of **pure noise**, random labels. Select the 20 features most correlated with the label, then estimate accuracy.

```python
X = rng.normal(size=(100, 10_000))
y = rng.choice([-1.0, 1.0], 100)

def pick(rows):
    return np.argsort(-np.abs(X[rows].T @ y[rows]))[:20]

def accuracy(chosen, train, test):
    w = X[train][:, chosen].T @ y[train]                  # a very simple linear rule
    return np.mean(np.sign(X[test][:, chosen] @ w) == y[test])

folds = np.array_split(np.arange(100), 10)
leaky_choice = pick(np.arange(100))                       # chosen using every label
leaky, honest = [], []
for test in folds:
    train = np.setdiff1d(np.arange(100), test)
    leaky.append(accuracy(leaky_choice, train, test))
    honest.append(accuracy(pick(train), train, test))     # chosen inside the fold
print(f"select first, then cross-validate: {np.mean(leaky):.2f}")
print(f"select inside each fold:           {np.mean(honest):.2f}")
```

```output
select first, then cross-validate: 0.95
select inside each fold:           0.55
```

The truth is 50%. **Selection is part of training** and must be repeated inside every split.

## Why the first estimate was so wrong

Among 10,000 columns of noise, some agree with the labels by chance, including the labels of the rows later held out. Selecting before splitting lets the test rows help choose the features. Cross-validating the whole procedure reports the honest 0.55.

## Cautions

A selected feature is not a cause. Among strongly correlated features the choice is close to arbitrary and may change from sample to sample.

## Practise

<details><summary>Where must a selection step sit in cross-validation?</summary>
Inside each training fold.
</details>

## Key terms

* **Filter, wrapper, embedded:** the three families of selection.
* **Selection bias:** optimism from choosing with the test rows in view.
