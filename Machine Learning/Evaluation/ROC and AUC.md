The **ROC curve** plots the true positive rate against the false positive rate over every threshold. **AUC** is the area under it.

**You need:** [[Precision, Recall and F1]] and [[Random Variables]].

## What AUC means

It is the probability that a random positive gets a higher score than a random negative. 0.5 is guessing; 1 is perfect ranking.

```python
import numpy as np
rng = np.random.default_rng(0)
def scored(n, share=0.1, gap=1.8):
    y = (rng.random(n) < share).astype(int)
    return rng.normal(gap * y, 1.0), y
score, y = scored(2000)
order = np.argsort(-score)
tpr = np.r_[0, np.cumsum(y[order]) / y.sum()]
fpr = np.r_[0, np.cumsum(1 - y[order]) / (1 - y).sum()]
area = np.sum((fpr[1:] - fpr[:-1]) * (tpr[1:] + tpr[:-1]) / 2)
pairs = np.mean(score[y == 1][:, None] > score[y == 0][None])
print(f"area under curve {area:.4f}   share of pairs ranked correctly {pairs:.4f}")
```

```output
area under curve 0.8844   share of pairs ranked correctly 0.8844
```

```bench
id: roc-curve
title: Every threshold at once
fallback: Change how well separated the classes are and watch the ROC curve bend.
```

## Only the order matters

```python
def auc(s):
    return np.mean(s[y == 1][:, None] > s[y == 0][None])
print(round(auc(score), 4), round(auc(1 / (1 + np.exp(-score))), 4), round(auc(score * 100 - 7), 4))
```

```output
0.8844 0.8844 0.8844
```

So AUC says nothing about whether the scores are good **probabilities** ([[Probability Calibration]]).

## Reading AUC

0.8844 means that if you pick one positive and one negative at random, the positive gets the higher score about 88 times in 100. It needs no threshold, which is its strength and also why it says nothing about any particular decision.

## With rare classes

The false positive rate divides by the many negatives, so it stays small while false alarms swamp the few positives. Look at the precision–recall curve too.

## Practise

<details><summary>AUC 0.2?</summary>
Worse than guessing: reversing the scores gives 0.8.
</details>

## Key terms

* **True positive rate:** recall.
* **False positive rate:** share of negatives flagged.
