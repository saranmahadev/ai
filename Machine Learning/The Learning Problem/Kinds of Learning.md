The main kinds of machine learning differ in the **feedback** available: correct answers, no answers, or rewards for actions.

**You need:** [[What Is Machine Learning]] and [[Types of Tasks]].

## Three kinds

| Kind | Data | Goal |
| --- | --- | --- |
| supervised | pairs (x, y) | predict y for new x |
| unsupervised | x only | find structure |
| reinforcement | actions and rewards | choose actions that earn the most reward over time |

**Self-supervised** learning makes its own labels by hiding part of the data, such as the next word of a sentence. **Semi-supervised** learning uses a few labels and much unlabelled data.

## One table, different questions

A shop has past orders. "Will this order be returned?" is supervised. "Which customers behave alike?" is unsupervised. "Which discount should this visitor see?" is reinforcement, since we only learn what happens for the discount we showed.

## Feel the difference

The same 300 points, first with labels, then without.

```python
import numpy as np
rng = np.random.default_rng(0)
X = np.vstack([rng.normal(0, 1, (150, 2)), rng.normal(3.5, 1, (150, 2))])
y = np.r_[np.zeros(150), np.ones(150)].astype(int)

# supervised: average each labelled class, then classify by the nearer average
centres = np.array([X[y == k].mean(axis=0) for k in (0, 1)])
def nearest(centres):
    return np.argmin(((X[:, None] - centres) ** 2).sum(axis=2), axis=1)
print("with labels, accuracy:", np.mean(nearest(centres) == y).round(3))

# unsupervised: find two groups with no labels at all
guess = X[[0, 1]]
for _ in range(10):
    group = nearest(guess)
    guess = np.array([X[group == k].mean(axis=0) for k in (0, 1)])
print("group sizes:", np.bincount(group))
agree = np.mean(group == y)
print("agreement with the hidden labels:", max(agree, 1 - agree).round(3))
```

```output
with labels, accuracy: 0.993
group sizes: [150 150]
agreement with the hidden labels: 0.993
```

The groups are found, but they are only "group 0" and "group 1". Nothing says what they mean, and another run could swap the names.

And reinforcement: two buttons pay off at unknown rates, and you learn only about the one you press.

```python
pay = [0.3, 0.6]
count, value = np.zeros(2), np.zeros(2)
for step in range(500):
    arm = rng.integers(2) if rng.random() < 0.1 else int(np.argmax(value))
    reward = float(rng.random() < pay[arm])
    count[arm] += 1
    value[arm] += (reward - value[arm]) / count[arm]
print("presses:", count.astype(int), " estimated rates:", value.round(2))
```

```output
presses: [ 33 467]  estimated rates: [0.36 0.61]
```

It occasionally tries the other button (exploration) and otherwise presses the best so far.

## Why the difference matters in practice

With labels you can check every answer. Without them you must judge whether the groups are useful. With rewards you only see the result of the action you took, so data collection and learning are one process.

## Choosing

Ask what you will know, and when. Labels cost money, so unlabelled data is far more plentiful, which is why large language models are pretrained by self-supervision.

## Practise

<details><summary>Predicting a house price from past sales is which kind?</summary>
Supervised regression.
</details>

## Key terms

* **Supervised:** learning from labelled examples.
* **Unsupervised:** finding structure without labels.
* **Self-supervised:** labels taken from the data itself.
