When two groups differ in base rate, no imperfect classifier can give them equal precision **and** equal error rates.

**You need:** [[Fairness Metrics]] and [[Bayes Theorem]].

## One identity

For any group with base rate r, precision P, false negative rate FNR:

$$\text{FPR} = \frac{r}{1-r}\cdot\frac{1-P}{P}\cdot(1-\text{FNR})$$

It follows from counting true and false positives. If P and FNR are equal for two groups but r differs, the false positive rates **must** differ.

```python
def fpr(r, precision, fnr):
    return r / (1 - r) * (1 - precision) / precision * (1 - fnr)

for r in (0.5, 0.3, 0.1):
    print(f"base rate {r}: false positive rate {fpr(r, 0.7, 0.3):.3f}")
```

```output
base rate 0.5: false positive rate 0.300
base rate 0.3: false positive rate 0.129
base rate 0.1: false positive rate 0.033
```

The only escapes are equal base rates or a perfect predictor.

## Reading the rates

The same precision and miss rate give false alarm rates of 0.30, 0.13 and 0.03 as the base rate falls. Nothing about the classifier's care changed; only how common the outcome is.

## The case that made it famous

In 2016 ProPublica reported that COMPAS, a US criminal risk score, wrongly labelled Black defendants who did not reoffend as high risk far more often than white ones. The vendor replied that the scores were about equally **predictive** for both. Both could be true: that is what the identity says (Chouldechova, [2017](https://arxiv.org/abs/1610.07524); Kleinberg, Mullainathan and Raghavan, [2016](https://arxiv.org/abs/1609.05807)).

## What it does not say

Not that fairness is hopeless. It says you cannot have every formal property at once, so someone must choose, and can also change the facts: better predictors, different interventions, or less harmful consequences of a positive label.

## Practise

<details><summary>With equal base rates, is the conflict forced?</summary>
No.
</details>

## Key terms

* **Impossibility result:** a proof that requirements cannot all hold.
