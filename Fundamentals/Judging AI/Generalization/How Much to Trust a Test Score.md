A test score is measured on a sample, so it carries **uncertainty**. "90% accurate" from 50 examples and from 50,000 are very different claims. An interval around the score says how different.

**You need:** [[Generalization]].

## The same model, different test sets

Suppose a model really is right 90% of the time. Measure it repeatedly on fresh samples:

```python
import random
random.seed(5)

for n in (50, 500, 5000):
    scores = [sum(random.random() < 0.9 for _ in range(n)) / n for _ in range(200)]
    print(f"{n:5} test examples: scores ranged from {min(scores):.1%} to {max(scores):.1%}")
```

```output
   50 test examples: scores ranged from 78.0% to 100.0%
  500 test examples: scores ranged from 84.8% to 93.6%
 5000 test examples: scores ranged from 88.9% to 91.1%
```

With 50 examples, luck alone moves the score by many points. Two models 3 points apart on such a test cannot be told apart.

## An interval

The Wilson score interval, published by Edwin Wilson in 1927, gives a range of true accuracies consistent with what was seen. The value 1.96 gives a 95% interval.

```python
from math import sqrt

def wilson(correct, n, z=1.96):
    p = correct / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return centre - half, centre + half

for n in (50, 500, 5000):
    low, high = wilson(round(0.9 * n), n)
    print(f"90% correct out of {n:5}: true accuracy plausibly {low:.1%} to {high:.1%}")
```

```output
90% correct out of    50: true accuracy plausibly 78.6% to 95.7%
90% correct out of   500: true accuracy plausibly 87.1% to 92.3%
90% correct out of  5000: true accuracy plausibly 89.1% to 90.8%
```

A hundred times more data makes the interval about ten times narrower: uncertainty shrinks with the square root of the sample size.

## What an interval does not cover

It assumes the test examples are independent and drawn from the same world the model will face. It says nothing about:

* a test set that does not resemble real use,
* examples that leaked from the training data,
* many related examples (20 photos of one patient are not 20 patients),
* picking the best of many models on the same test set, which inflates the winner.

## Reading the spread

With 50 examples each answer is worth two points of accuracy, so a few lucky or unlucky cases swing the score widely. Report the interval beside the score and the reader can judge whether a difference means anything.

## Comparing two models

Test both on the **same** examples and look at where they disagree. If A is right on 30 cases that B gets wrong, and B on 12 that A gets wrong, that 30 to 12 split is the evidence; the thousands they both get right tell you nothing about which is better.

## Quick check

<details><summary>A model scores 100% on 10 examples. Is it perfect?</summary>
No. The Wilson interval for 10 out of 10 reaches down to about 72%.
</details>

## Sources

* Edwin B. Wilson, *Probable Inference, the Law of Succession, and Statistical Inference*, Journal of the American Statistical Association, 1927.

## Key terms

* **Confidence interval:** a range of values consistent with the measurement.
