Accuracy is the share of correct predictions. When one class is rare it can be high while the model is useless. The **confusion matrix** shows what actually happens.

**You need:** [[Measuring Performance]], [[Logistic Regression as a Classifier]] and [[Conditional Probability]].

## Four outcomes

![A two by two grid of true positives, false negatives, false positives and true negatives.](_figures/confusion.svg)

```python
import numpy as np
rng = np.random.default_rng(0)
def scored(n, share=0.1, gap=1.8):
    y = (rng.random(n) < share).astype(int)
    return rng.normal(gap * y, 1.0), y
score, y = scored(2000)
pred = (score > 1.5).astype(int)
tp = np.sum((pred == 1) & (y == 1)); fn = np.sum((pred == 0) & (y == 1))
fp = np.sum((pred == 1) & (y == 0)); tn = np.sum((pred == 0) & (y == 0))
print(f"TP {tp}  FN {fn}  FP {fp}  TN {tn}")
print("accuracy      ", round((tp + tn) / len(y), 3))
print("always say no ", round(np.mean(y == 0), 3))
```

```output
TP 124  FN 86  FP 134  TN 1656
accuracy       0.89
always say no  0.895
```

This model finds 124 of the rare cases, yet its accuracy is slightly **below** that of never finding any.

```bench
id: confusion-matrix
title: Move the threshold, watch the counts
fallback: Change the threshold and the share of positives and watch the four counts and accuracy.
```

## Choose by cost

Give each error a price and pick the threshold that minimises the total.

```python
def cost(t, miss=20, alarm=1):
    pred = score > t
    return miss * np.sum(~pred & (y == 1)) + alarm * np.sum(pred & (y == 0))

grid = np.round(np.arange(-1, 4, 0.1), 1)
for miss in (1, 20):
    best = min(grid, key=lambda t: cost(t, miss=miss))
    print(f"a miss costs {miss:2} false alarms: best threshold {best}, total cost {cost(best, miss=miss)}")
```

```output
a miss costs  1 false alarms: best threshold 2.0, total cost 167
a miss costs 20 false alarms: best threshold 0.2, total cost 1022
```

The dearer a miss, the lower the threshold.

## Reading the four counts

Of 210 real positives the model finds 124 and misses 86. It also flags 134 negatives. Accuracy, 0.89, is slightly below the 0.895 from flagging nothing, yet the model is far more useful if finding positives is the job.

## More than two classes

The matrix becomes k × k and shows which classes are confused. **Macro** averaging treats classes equally; **micro** averaging treats examples equally.

## Practise

<details><summary>Of 1,000 cases 10 are positive; a model finds none. Accuracy?</summary>
99%.
</details>

## Key terms

* **False positive:** a false alarm.
* **False negative:** a miss.
