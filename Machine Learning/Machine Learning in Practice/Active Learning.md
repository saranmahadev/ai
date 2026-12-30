Unlabelled data is often plentiful and **labels are expensive**. **Active learning** lets the model choose which examples a person should label next, so that each label teaches it more.

**You need:** [[The ML Workflow]].

## The loop

1. Train on the few labels you have.
2. Score the unlabelled pool.
3. Ask a person to label the most informative items.
4. Add them and repeat.

## Which items are informative?

| Strategy | Picks | Weakness |
| --- | --- | --- |
| **Uncertainty** | items the model is least sure of | can chase noise and outliers |
| **Disagreement** | items several models disagree on | needs several models |
| **Diversity** | items unlike those already chosen | ignores the model's doubts |

Practical systems mix uncertainty with diversity. A standard overview is Burr Settles' [Active Learning Literature Survey](https://minds.wisconsin.edu/handle/1793/60660).

## Uncertainty against random

Two classes are separated by a line. Each run starts with four labels and adds one at a time.

```python
import numpy as np

def fit(X, y, steps=300):
    w = np.zeros(X.shape[1])
    for _ in range(steps):
        w -= 0.5 * (X.T @ (1 / (1 + np.exp(-X @ w)) - y) / len(y) + 0.01 * w)
    return w

def run(strategy, seed, budget=40):
    rng = np.random.default_rng(seed)
    X = np.c_[rng.uniform(-1, 1, (2000, 2)), np.ones(2000)]
    y = (X[:, 0] + 0.5 * X[:, 1] > 0.3).astype(float)
    pool, test = np.arange(1000), np.arange(1000, 2000)
    have = list(np.r_[pool[y[pool] == 0][:2], pool[y[pool] == 1][:2]])
    accuracy = {}
    while len(have) <= budget:
        w = fit(X[have], y[have])
        if len(have) in (10, 20, 40):
            accuracy[len(have)] = np.mean((X[test] @ w > 0) == y[test])
        rest = np.setdiff1d(pool, have)
        pick = rest[np.argmin(np.abs(X[rest] @ w))] if strategy == "uncertain" else rng.choice(rest)
        have.append(pick)
    return accuracy

for strategy in ("random", "uncertain"):
    runs = [run(strategy, seed) for seed in range(20)]
    print(f"{strategy:9}", "  ".join(f"{n} labels: {np.mean([r[n] for r in runs]):.1%}" for n in (10, 20, 40)))
```

```output
random    10 labels: 91.3%  20 labels: 93.0%  40 labels: 95.4%
uncertain 10 labels: 95.9%  20 labels: 97.9%  40 labels: 98.9%
```

## Reading the two rows

Compare them at the same number of labels. Asking about items near the boundary teaches where the boundary is; a random item usually confirms something the model already knows. The result is an average over 20 runs, and on a harder or noisier problem the gap can shrink or reverse.

## The catch: your labels are no longer a fair sample

Chosen items are deliberately unusual. **Never measure accuracy on them.** Keep a separate test set drawn at random, labelled once and left alone, as in [[Cross-Validation]].

## Where it goes wrong

* The first model is poor, so its doubts are poor guides. Start with a random batch.
* It can spend the budget on unlabelable or broken items.
* A class it has never seen may look confident and never be asked about. Mix in some random picks.
* Labellers get only the hard cases, and make more mistakes.

## When to use it

When a label costs much more than running the model, as with medical images or legal review. If labels are cheap, label at random and keep it simple.

## Practise

<details><summary>Why not report accuracy on the actively chosen labels?</summary>
They were selected for being hard, so they do not represent the data the model will meet.
</details>

<details><summary>Why keep some random picks in every batch?</summary>
To find regions the model is wrongly confident about, which uncertainty alone never asks about.
</details>

## Key terms

* **Uncertainty sampling:** labelling the items the model is least sure about.
