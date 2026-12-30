A **generative** classifier models how each class produces data, then applies Bayes' rule. A **discriminative** one models the decision directly.

**You need:** [[Naive Bayes]] and [[Logistic Regression as a Classifier]].

## Two ways to tell languages apart

One person learns to speak French and Spanish, then judges which a sentence sounds like. Another only learns the tell-tale differences. The first learned more, and could also compose sentences; the second spent all effort on the boundary.

## The difference

| | Generative | Discriminative |
| --- | --- | --- |
| learns | P(x \| y) and P(y) | P(y \| x) |
| examples | naive Bayes, Gaussian models | logistic regression, SVM |
| can also | sample data, handle missing inputs | usually more accurate with much data |

## When the assumption is wrong

The generative model here assumes each class is one Gaussian with a shared spread. Then add easy, far-away class-1 points.

```python
import numpy as np
rng = np.random.default_rng(0)
def cloud(mean, n):
    return rng.normal(mean, 0.7, (n, 2))
X = np.vstack([cloud([-1, 0], 100), cloud([1, 0], 100)])
y = np.r_[np.zeros(100), np.ones(100)]

def generative(X, y):
    m0, m1 = X[y == 0].mean(axis=0), X[y == 1].mean(axis=0)
    D = np.where(y[:, None] == 0, X - m0, X - m1)
    w = np.linalg.solve(D.T @ D / len(y), m1 - m0)
    return w, -w @ (m0 + m1) / 2 + np.log(y.mean() / (1 - y.mean()))

def discriminative(X, y):
    A, w = np.c_[np.ones(len(X)), X], np.zeros(3)
    for _ in range(3000):
        p = 1 / (1 + np.exp(-A @ w))
        w -= 0.3 * A.T @ (p - y) / len(y)
    return w[1:], w[0]

X2 = np.vstack([X, cloud([9, 0], 60)])
y2 = np.r_[y, np.ones(60)]
for name, fit in (("generative", generative), ("discriminative", discriminative)):
    for label, (A, b_) in (("clean", (X, y)), ("plus far points", (X2, y2))):
        w, b = fit(A, b_)
        print(f"{name:15} {label:16} accuracy on original points {np.mean((X @ w + b > 0) == y):.3f}")
```

```output
generative      clean            accuracy on original points 0.935
generative      plus far points  accuracy on original points 0.850
discriminative  clean            accuracy on original points 0.940
discriminative  plus far points  accuracy on original points 0.940
```

The far points stretch the Gaussian model's idea of class 1 and move its boundary. Logistic regression barely reacts to points it already classifies with confidence.

## When generative wins

With little data and a roughly right assumption, the generative model reaches its best accuracy sooner (Ng and Jordan, 2001).

## The other meaning

Today's generative AI is the same idea grown large: model the data distribution well enough to sample from it ([[Generative AI]]).

## Practise

<details><summary>Which can generate a new example of a class?</summary>
The generative model.
</details>

## Key terms

* **Generative:** models the data.
* **Discriminative:** models the decision.
