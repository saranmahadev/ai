To check whether a model treats groups fairly you must first say what "fairly" means. Several reasonable definitions exist, and they conflict.

**You need:** [[Precision, Recall and F1]], [[Bias in Data]] and [[Conditional Probability]].

## Three families

| Criterion | Requires equal across groups |
| --- | --- |
| demographic parity | share given the positive decision |
| equalised odds | true and false positive rates |
| predictive parity | precision |

## One model, two groups

Both groups' scores are **calibrated**: a score of p means probability p in either group. Only the mix of scores differs.

```python
import numpy as np
rng = np.random.default_rng(0)
def group(a, b, n=200_000):
    p = rng.beta(a, b, n)
    return p, rng.random(n) < p
groups = {"A": group(4, 4), "B": group(2, 6)}

def report(thresholds):
    for name, (p, y) in groups.items():
        d = p > thresholds[name]
        print(f"  {name}: base rate {y.mean():.2f}  selected {d.mean():.2f}  true+ {d[y].mean():.2f}  false+ {d[~y].mean():.2f}  precision {y[d].mean():.2f}")

print("same threshold"); report({"A": 0.5, "B": 0.5})
match = np.quantile(groups["B"][0], 1 - np.mean(groups["A"][0] > 0.5))
print("equal selection rates, threshold for B =", round(float(match), 2)); report({"A": 0.5, "B": match})
```

```output
same threshold
  A: base rate 0.50  selected 0.50  true+ 0.64  false+ 0.36  precision 0.64
  B: base rate 0.25  selected 0.06  true+ 0.14  false+ 0.03  precision 0.58
equal selection rates, threshold for B = 0.23
  A: base rate 0.50  selected 0.50  true+ 0.64  false+ 0.36  precision 0.64
  B: base rate 0.25  selected 0.50  true+ 0.73  false+ 0.42  precision 0.37
```

One threshold gives unequal selection and error rates. Forcing equal selection lowers precision for B.

```bench
id: fairness-metrics
title: Which fairness?
fallback: Set thresholds for two groups and watch which fairness measures can be equal.
```

Why no threshold satisfies them all: [[The Impossibility of Fairness]].

## Reading the two runs

With one threshold, 50% of group A and 6% of group B are selected. Lowering B's threshold equalises selection but drops its precision from 0.58 to 0.37. Each rule fixes one gap and opens another.

## Choosing

Ask what harm each error does and to whom. For a loan, a false rejection; for an arrest, a false accusation. The choice is about values and often law, and should be made openly. Fairness of a number is not fairness of a system: who is measured, who can appeal and what happens next also matter.

## Practise

<details><summary>Screening for a disease: which rate matters most to equalise?</summary>
The true positive rate, so that cases are found equally in each group.
</details>

## Key terms

* **Base rate:** how common the positive outcome is in a group.
