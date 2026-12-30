Two models fine-tuned from the **same base** can sometimes be combined by averaging their weights.

**You need:** [[Catastrophic Forgetting in Fine-Tuning]].

## Why averaging can work at all

Two fine-tunes of one base start from the same point and usually move a short distance from it. Their weights therefore still correspond to one another, and a point between them often behaves sensibly.

## Try it

```python
import numpy as np
from sklearn.datasets import load_digits
X, y = load_digits(return_X_y=True)
X = np.c_[X / 16, np.ones(len(X))]
order = np.random.default_rng(0).permutation(len(y))
train_set, test_set = order[:1200], order[1200:]

def train(W, index, steps=300, lr=0.5):
    W = W.copy()
    for _ in range(steps):
        z = X[index] @ W
        p = np.exp(z - z.max(1, keepdims=True))
        p /= p.sum(1, keepdims=True)
        p[np.arange(len(index)), y[index]] -= 1
        W -= lr * X[index].T @ p / len(index)
    return W

def accuracy(W, digits):
    index = test_set[np.isin(y[test_set], digits)]
    return (np.argmax(X[index] @ W, 1) == y[index]).mean()

old, new = [0, 1, 2, 3, 4], [5, 6, 7, 8, 9]
old_data, new_data = train_set[np.isin(y[train_set], old)], train_set[np.isin(y[train_set], new)]

base = train(np.zeros((65, 10)), train_set, steps=5)        # a weak shared starting point
A = train(base, old_data, steps=100)                        # specialist in 0-4
B = train(base, new_data, steps=100)                        # specialist in 5-9
for name, W in (("base", base), ("specialist A", A), ("specialist B", B), ("average", (A + B) / 2)):
    print(f"{name:13} 0-4 {accuracy(W, old):4.0%}   5-9 {accuracy(W, new):4.0%}")
```

```output
base          0-4  90%   5-9  84%
specialist A  0-4  99%   5-9   0%
specialist B  0-4   0%   5-9  97%
average       0-4  89%   5-9  92%
```

The average does both jobs, where each specialist fails completely at the other, at no training cost. Here the shared base already managed both fairly well, which is what averaging returns towards; it will usually stay below a model properly trained on everything.

```bench
id: model-merge-tradeoff
title: Blend two models
fallback: Change the mixing weight and watch performance on each task.
```

## When it works

Models must share architecture and base. Fine-tunes often stay in a region where averaging is meaningful ([model soups](https://arxiv.org/abs/2203.05482)); two models trained from scratch do not. [Task arithmetic](https://arxiv.org/abs/2212.04089) adds and subtracts the changes each fine-tune made. Always evaluate the result.

## Practise

<details><summary>Why can two independently trained networks not be averaged?</summary>
Their hidden units are in different orders and roles, so the average mixes unrelated things.
</details>

## Key terms

* **Model soup:** an average of several fine-tuned models' weights.
