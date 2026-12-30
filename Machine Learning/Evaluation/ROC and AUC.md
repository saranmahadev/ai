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

## Six examples, one threshold at a time

```python
labels = [1, 1, 0, 1, 0, 0]                  # already sorted by score, highest first
tp = fp = 0
for rank, label in enumerate(labels, 1):
    tp, fp = tp + label, fp + (1 - label)
    print(f"flag the top {rank}: true positive rate {tp / 3:.2f}, false positive rate {fp / 3:.2f}")
```

```output
flag the top 1: true positive rate 0.33, false positive rate 0.00
flag the top 2: true positive rate 0.67, false positive rate 0.00
flag the top 3: true positive rate 0.67, false positive rate 0.33
flag the top 4: true positive rate 1.00, false positive rate 0.33
flag the top 5: true positive rate 1.00, false positive rate 0.67
flag the top 6: true positive rate 1.00, false positive rate 1.00
```

Each step down the list moves the curve **up** if the next example is a positive and **right** if it is a negative. A perfect ranking goes straight up first and then across. Here one negative slipped above a positive, which cuts one small square off the area: AUC is 8/9.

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

Here is the same ROC point, 80% of positives found at 5% false alarms, with common and with rare positives:

```python
for share in (0.5, 0.01):
    positives, negatives = 100_000 * share, 100_000 * (1 - share)
    tp, fp = 0.80 * positives, 0.05 * negatives          # the same point on the ROC curve
    print(f"positives {share:4.0%}: {tp:,.0f} found, {fp:,.0f} false alarms, precision {tp / (tp + fp):.2f}")
```

```output
positives  50%: 40,000 found, 2,500 false alarms, precision 0.94
positives   1%: 800 found, 4,950 false alarms, precision 0.14
```

The ROC curve cannot tell these apart, since both rates are computed within one class. A user of the flags certainly can.

## Practise

<details><summary>AUC 0.2?</summary>
Worse than guessing: reversing the scores gives 0.8.
</details>

## Key terms

* **True positive rate:** recall.
* **False positive rate:** share of negatives flagged.
