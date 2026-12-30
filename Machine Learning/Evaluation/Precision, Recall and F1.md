**Precision** asks how many alarms were right. **Recall** asks how many real cases were caught. Moving the threshold trades one for the other.

**You need:** [[Accuracy and the Confusion Matrix]], [[Continuous Distributions]] and [[Logistic Regression as a Classifier]].

## The fishing net

A wide net catches most of the fish you want and much else besides: high recall, low precision. A narrow one brings up mostly the right fish but lets many swim past.

## Definitions

$$\text{precision} = \frac{TP}{TP+FP}, \quad \text{recall} = \frac{TP}{TP+FN}, \quad F_1 = \frac{2PR}{P+R}$$

F1 is the **harmonic** mean, which stays low unless both are high.

```python
import numpy as np
rng = np.random.default_rng(0)
def scored(n, share=0.1, gap=1.8):
    y = (rng.random(n) < share).astype(int)
    return rng.normal(gap * y, 1.0), y
score, y = scored(2000)
for t in (0.0, 0.9, 1.5, 2.5):
    pred = score > t
    tp = np.sum(pred & (y == 1))
    P, R = tp / pred.sum(), tp / y.sum()
    print(f"threshold {t}: precision {P:.2f}  recall {R:.2f}  F1 {2 * P * R / (P + R):.2f}  plain average {(P + R) / 2:.2f}")
```

```output
threshold 0.0: precision 0.19  recall 0.96  F1 0.31  plain average 0.57
threshold 0.9: precision 0.33  recall 0.77  F1 0.46  plain average 0.55
threshold 1.5: precision 0.48  recall 0.59  F1 0.53  plain average 0.54
threshold 2.5: precision 0.78  recall 0.22  F1 0.34  plain average 0.50
```

```bench
id: pr-tradeoff
title: Precision against recall
fallback: Slide the threshold and trace the precision–recall curve.
```

## Precision depends on how common the class is

The same model, used where positives are rarer:

```python
for share in (0.5, 0.1, 0.01):
    s, c = scored(200_000, share)
    pred = s > 1.5
    print(f"share {share:4}: recall {np.mean(pred[c == 1]):.2f}  precision {np.mean(c[pred] == 1):.2f}")
```

```output
share  0.5: recall 0.62  precision 0.90
share  0.1: recall 0.62  precision 0.51
share 0.01: recall 0.60  precision 0.08
```

Recall barely moves; precision collapses. A test that looks good in a balanced study can mostly raise false alarms in the field.

## Why precision collapsed

At a share of 0.01 there are 99 negatives for each positive. Even a small rate of false alarms among so many negatives outnumbers the true detections, so only 8% of alarms are real.

## Weighting

Fβ weights recall β times as heavily as precision. **Average precision** summarises the whole curve.

## Practise

<details><summary>Precision 1.0, recall 0.1. F1?</summary>
About 0.18.
</details>

## Key terms

* **Harmonic mean:** an average dominated by the smaller value.
