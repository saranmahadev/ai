Train on something new and the old can be overwritten.

**You need:** [[Fine-Tuning for a Specific Task]].

## Why it happens

Every weight is shared by everything the model can do. Gradients from the new data move weights wherever that helps the new task, and nothing in the loss speaks for the old one.

## See it

A classifier learns digits 0–4, then is trained only on 5–9:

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

W0 = train(np.zeros((65, 10)), old_data)
W_new = train(W0, new_data)
mixed = np.r_[new_data, old_data[:50]]                       # keep a few old examples
W_replay = train(W0, mixed)
for name, W in (("after old digits", W0), ("then new only", W_new), ("then new + 50 old", W_replay)):
    print(f"{name:18} old {accuracy(W, old):4.0%}   new {accuracy(W, new):4.0%}")
```

```output
after old digits   old  99%   new   0%
then new only      old   1%   new  97%
then new + 50 old  old  76%   new  97%
```

Nothing told it to keep the old skill, so it did not. A few old examples (**replay**) keep much of it.

```bench
id: catastrophic-forgetting
title: Learn and lose
fallback: Fine-tune on new data and watch performance on the old task.
```

## Reading the three lines

Training on the new digits alone takes old accuracy from 99% to 1% while new reaches 97%. Mixing in only 50 old examples keeps old accuracy at 76% with no loss on the new. Test the old abilities after every fine-tune: nothing in the training loss will warn you.

## Other protections

Lower learning rate, fewer steps, adapters that leave original weights unchanged ([[LoRA and QLoRA]]), and penalties for moving important weights ([Kirkpatrick and others, 2017](https://arxiv.org/abs/1612.00796)).

## Practise

<details><summary>How would you notice forgetting in production?</summary>
Only if your eval set includes the old tasks too.
</details>

## Key terms

* **Replay:** mixing old training examples into new training.
