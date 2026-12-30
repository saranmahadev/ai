Why did the model say that? Some models can be read; for others we probe from outside.

**You need:** [[Logistic Regression as a Classifier]], [[Random Forests]] and [[Correlation vs Causation]].

## Permutation importance

Shuffle one column and measure the damage.

```python
import numpy as np
rng = np.random.default_rng(0)
n = 4000
signal = rng.normal(size=n)
twin = signal + rng.normal(0, 0.1, n)                # nearly a copy
noise = rng.normal(size=n)
y = (signal + rng.normal(0, 0.5, n) > 0).astype(float)

def fit(X):
    A, w = np.c_[np.ones(n), X], np.zeros(X.shape[1] + 1)
    for _ in range(2000):
        w -= 0.3 * A.T @ (1 / (1 + np.exp(-A @ w)) - y) / n
    return w

def importance(X, w):
    acc = lambda Z: np.mean((np.c_[np.ones(n), Z] @ w > 0) == y)
    out = []
    for j in range(X.shape[1]):
        Z = X.copy(); Z[:, j] = rng.permutation(Z[:, j])
        out.append(round(float(acc(X) - acc(Z)), 3))
    return out

for name, X in (("signal, noise", np.c_[signal, noise]), ("signal, twin, noise", np.c_[signal, twin, noise])):
    print(f"{name:20} {importance(X, fit(X))}")
```

```output
signal, noise        [0.366, 0.002]
signal, twin, noise  [0.214, 0.054, -0.001]
```

With a near copy present, the two **share** the credit and each looks less important.

## Reading the importances

Shuffling the signal column costs 0.366 and shuffling noise almost nothing. Add a near copy and the signal's figure falls to 0.214 with the twin at 0.054, because the model can still lean on the other copy.

## Explaining one prediction

For a linear model, each feature's contribution is its weight times its distance from the average.

```python
w = fit(np.c_[signal, noise])
case = np.array([1.5, -2.0])
print(np.round(w[1:] * (case - np.c_[signal, noise].mean(axis=0)), 2))
```

```output
[ 5.3  -0.19]
```

**SHAP** (Lundberg and Lee, 2017) extends this idea to any model using Shapley values from game theory. **LIME** (Ribeiro and others, 2016) fits a simple model near one example.

## Limits

These describe the **model**, not the world. An important feature is not a cause. Explanations built by perturbing inputs can be fooled, and a plausible explanation is not proof that it is faithful. When stakes are high, prefer a model that can be read directly if it performs nearly as well.

## Practise

<details><summary>A feature has zero permutation importance. Is it unrelated to the outcome?</summary>
No: the model may rely on a correlated feature instead.
</details>

## Key terms

* **Global, local explanation:** about the whole model, or one prediction.
