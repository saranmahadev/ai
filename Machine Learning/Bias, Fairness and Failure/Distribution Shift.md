A model is trained on one world and used in another. When they differ, accuracy falls, often silently.

**You need:** [[Bias in Data]], [[Train, Validation and Test Sets]] and [[Logistic Regression as a Classifier]].

## Kinds of shift

| Name | What changes | Example |
| --- | --- | --- |
| covariate shift | the inputs | a new camera |
| label shift | how common classes are | a disease outbreak |
| concept drift | the link from input to answer | spammers change tactics |

## Watch it happen

```python
import numpy as np
rng = np.random.default_rng(0)
truth = lambda x: (np.sin(x) > 0).astype(float)
x = rng.uniform(-2, 2, 500)
A = np.c_[np.ones(500), x]
w = np.zeros(2)
for _ in range(3000):
    w -= 0.5 * A.T @ (1 / (1 + np.exp(-A @ w)) - truth(x)) / 500
for low, high in ((-2, 2), (0, 4), (2, 6)):
    t = rng.uniform(low, high, 10_000)
    p = 1 / (1 + np.exp(-(w[0] + w[1] * t)))
    print(f"inputs in [{low}, {high}]: accuracy {np.mean((p > 0.5) == truth(t)):.2f}  average confidence {np.mean(np.maximum(p, 1 - p)):.2f}")
```

```output
inputs in [-2, 2]: accuracy 1.00  average confidence 0.97
inputs in [0, 4]: accuracy 0.79  average confidence 0.99
inputs in [2, 6]: accuracy 0.29  average confidence 1.00
```

Far from its training data the model is **more** confident and less right.

```bench
id: distribution-shift
title: When the world moves
fallback: Shift the inputs away from the training data and watch accuracy fall.
```

## Why confidence rises

A linear classifier grows more certain the further a point lies from its boundary, whether or not it has ever seen anything out there. Confidence is a distance, not a measure of experience.

## Learning the wrong cue

A pneumonia model can learn which hospital an X-ray came from, since that predicts the illness rate, and then fail elsewhere (Zech and others, [2018](https://doi.org/10.1371/journal.pmed.1002683)). Test on sites, times and groups the model never saw.

## Detect and respond

Without labels, monitor the inputs.

```python
def psi(a, b, bins=10):
    edges = np.quantile(a, np.linspace(0, 1, bins + 1))[1:-1]
    share = lambda v: np.bincount(np.searchsorted(edges, v), minlength=bins) / len(v) + 1e-6
    p, q = share(a), share(b)
    return float(np.sum((q - p) * np.log(q / p)))
print(round(psi(x, rng.uniform(-2, 2, 500)), 3), round(psi(x, rng.uniform(0, 4, 500)), 2))
```

```output
0.039 5.57
```

Input drift does not always mean worse accuracy, and concept drift can leave inputs unchanged. Sample and label live data regularly, retrain, and have a fallback.

## Practise

<details><summary>Which shift can input monitoring miss entirely?</summary>
Concept drift.
</details>

## Key terms

* **Drift:** change over time in the data a model meets.
