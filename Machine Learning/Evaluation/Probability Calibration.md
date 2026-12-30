A model is **calibrated** if, among cases it gives 0.7, about 70% are positive. Ranking well and being calibrated are different things.

**You need:** [[ROC and AUC]] and [[Logistic Regression as a Classifier]].

## The reliability table

Group predictions and compare the average prediction with what happened. Here a model is overconfident: its log-odds are twice too large.

```python
import numpy as np
rng = np.random.default_rng(0)
n = 100_000
z = rng.normal(0, 1.5, n)
y = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
p = 1 / (1 + np.exp(-2 * z))

def table(p):
    bins = np.minimum((p * 5).astype(int), 4)
    ece = 0.0
    for b in range(5):
        m = bins == b
        print(f"  predicted {p[m].mean():.2f}   observed {y[m].mean():.2f}")
        ece += m.mean() * abs(p[m].mean() - y[m].mean())
    print(f"  expected calibration error {ece:.3f}")

table(p)
```

```output
  predicted 0.07   observed 0.18
  predicted 0.29   observed 0.39
  predicted 0.50   observed 0.49
  predicted 0.71   observed 0.61
  predicted 0.93   observed 0.82
  expected calibration error 0.099
```

![A reliability diagram: an overconfident model's curve is flatter than the diagonal of perfect calibration.](_figures/reliability.svg)

## The forecaster's test

Collect all the days a forecaster said "70% rain". If it rained on about 70% of them, the forecasts can be taken at their word. If it rained on 61%, they are overconfident.

## Repair it

**Temperature scaling** divides the log-odds by one number, chosen on held-out data.

```python
logit = 2 * z
def loss(T, m):
    q = 1 / (1 + np.exp(-logit[m] / T))
    return -np.mean(y[m] * np.log(q + 1e-12) + (1 - y[m]) * np.log(1 - q + 1e-12))
held = slice(0, 20_000)
T = min(np.arange(0.5, 4.01, 0.1), key=lambda T: loss(T, held))
print("temperature", round(float(T), 1))
table(1 / (1 + np.exp(-logit / T)))
```

```output
temperature 2.0
  predicted 0.11   observed 0.12
  predicted 0.30   observed 0.30
  predicted 0.50   observed 0.49
  predicted 0.70   observed 0.70
  predicted 0.89   observed 0.89
  expected calibration error 0.002
```

Accuracy and AUC are unchanged, since the order is the same.

## Why one number can fix it

The model's log-odds were exactly twice too large, so dividing by 2 restores them, and the error falls from 0.099 to 0.002. Real miscalibration is rarely so tidy; check the reliability table after any repair.

## Other methods, other scores

Platt scaling fits a slope and an intercept; isotonic regression fits any increasing curve and needs more data. The **Brier score**, the mean squared error of probabilities, rewards both calibration and sharpness.

Modern neural networks are often overconfident (Guo and others, [2017](https://arxiv.org/abs/1706.04599)).

## Practise

<details><summary>A model always predicts the overall positive rate. Calibrated?</summary>
Yes, and useless: it cannot tell cases apart.
</details>

## Key terms

* **Calibration:** agreement of predicted and observed frequencies.
