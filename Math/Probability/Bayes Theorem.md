**Bayes' theorem** reverses a conditional probability. You know how often the evidence appears when a hypothesis is true; you want how likely the hypothesis is once you see the evidence.

**You need:** [[Conditional Probability]] and [[Probability Rules]].

## Two lines of proof

The product rule writes P(H and E) both ways: P(E | H) P(H) = P(H | E) P(E). So

$$P(H \mid E) = \frac{P(E \mid H)\,P(H)}{P(E \mid H)\,P(H) + P(E \mid \lnot H)\,P(\lnot H)}$$

P(H) is the **prior**, P(E | H) the **likelihood**, P(H | E) the **posterior**. The result is named after Thomas Bayes, whose essay was published after his death, in 1763.

## Count people

1% are ill. A test catches 90% of the ill and wrongly flags 9% of the healthy.

![A tree splitting 1,000 people into 10 ill and 990 healthy, then by test result: 9 true positives and 89 false positives.](_figures/test-tree.svg)

Of about 98 positives, 9 are ill: **9%**. The healthy are so many that their small error rate outnumbers the real cases.

```bench
id: bayes-frequency
title: 1,000 people, one test
fallback: Change the prior, sensitivity and false positive rate and see how many positive results are real.
```

**Try this**

1. Raise the prior from 1% to 30% without touching the test.
2. Lower the false positive rate to 1% and compare with raising sensitivity to 100%.

**What you should notice**

For a rare condition, false positives matter far more than sensitivity.

## Updating again and again

In **odds** form, the update is a multiplication: posterior odds = prior odds × likelihood ratio. Here the ratio is 0.9 / 0.09 = 10. A second test multiplies by 10 again, **provided its errors are independent of the first**.

```python
odds = 1 / 99
for test in (1, 2, 3):
    odds *= 0.90 / 0.09
    print(test, round(odds / (1 + odds), 4))
```

```output
1 0.0917
2 0.5025
3 0.9099
```

## Reading the tests

One positive takes the chance from 1% to 9%, two to 50%, three to 91%. Each multiplies the odds by ten. Repeating the **same** test on the same sample would not count, since its errors would repeat too.

## A spam filter

40% of mail is spam. "prize" appears in 95% of spam and 2% of the rest.

```python
posterior = 0.95 * 0.4 / (0.95 * 0.4 + 0.02 * 0.6)
print(round(posterior, 3))
```

```output
0.969
```

## The same test, different people

```python
def update(prior, if_ill=0.90, if_healthy=0.09):
    """Probability of illness after a positive and after a negative result."""
    pos = if_ill * prior / (if_ill * prior + if_healthy * (1 - prior))
    neg = (1 - if_ill) * prior / ((1 - if_ill) * prior + (1 - if_healthy) * (1 - prior))
    return pos, neg

for prior in (0.001, 0.01, 0.10, 0.50):
    pos, neg = update(prior)
    print(f"before the test {prior:6.1%}:  after a positive {pos:6.1%}   after a negative {neg:6.2%}")
```

```output
before the test   0.1%:  after a positive   1.0%   after a negative  0.01%
before the test   1.0%:  after a positive   9.2%   after a negative  0.11%
before the test  10.0%:  after a positive  52.6%   after a negative  1.21%
before the test  50.0%:  after a positive  90.9%   after a negative  9.90%
```

One test, four very different meanings. Screening everyone, where 1 in 1,000 is ill, a positive result is still very likely wrong. In a clinic where half the patients are ill, the same positive is strong evidence. A negative result is reassuring everywhere, but less so as the prior rises. So "how accurate is the test?" has no answer without asking "used on whom?". The same holds for a fraud or spam detector moved to a place where the thing it looks for is rarer.

## Common mistakes

* Reading P(E | H) as P(H | E).
* Ignoring the prior (**base-rate neglect**).
* Counting the same evidence twice.

## Practise

<details><summary>Can evidence raise a hypothesis to certainty if its prior is zero?</summary>
No. Zero times any likelihood stays zero.
</details>

## Key terms

* **Prior:** the probability before the evidence.
* **Posterior:** the probability after it.
* **Likelihood ratio:** how much more often the evidence appears if the hypothesis is true.
