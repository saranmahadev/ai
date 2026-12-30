**Machine learning** builds a program from examples instead of hand-written rules. You choose a family of possible programs, say what "wrong" costs, and search the family for a member that does well on the examples, hoping it also does well on new cases.

**You need:** [[Rules vs Learning]], [[A Model Is a Function]] and [[Loss Functions]].

## The pieces, stated precisely

| Piece | Symbol | Spam filter |
| --- | --- | --- |
| input | x | number of spammy words |
| label | y | spam or not |
| model family (**hypothesis space**) | { f_θ } | "spam if x > t", one for each t |
| loss | ℓ(prediction, y) | 1 if wrong, else 0 |
| learning algorithm | picks θ | try each t |

What we care about is the average loss on **future** examples, the **risk**:

$$R(\theta) = E_{(x,y)}\big[\ell(f_\theta(x), y)\big]$$

It cannot be computed, because the future is not available. What can be computed is the average over the n examples in hand, the **empirical risk**:

$$\hat R(\theta) = \frac1n\sum_{i=1}^{n}\ell(f_\theta(x_i), y_i)$$

Choosing the θ that minimises R̂ is **empirical risk minimisation**. Most of machine learning is this, with different families, losses and search methods. The gap between R and R̂ is the whole difficulty.

## Why two different errors

A student who memorises last year's answers scores perfectly on last year's paper. What matters is the next paper. Empirical risk is last year's score and risk is the next one, and a method is useful only to the extent that the first tells you about the second.

## The smallest learner

```python
import numpy as np
ham  = np.array([0, 1, 2, 2, 3, 4])
spam = np.array([3, 5, 6, 7, 8, 9])
x = np.r_[ham, spam]
y = np.r_[np.zeros(6), np.ones(6)]

def empirical_risk(t):
    return np.mean((x > t) != y)

thresholds = np.arange(-0.5, 10, 1.0)
for t in (2.5, 3.5, 4.5, 5.5):
    print(f"t={t}  wrong on {empirical_risk(t):.3f} of examples")
best = min(thresholds, key=empirical_risk)
print("learned threshold:", best)
```

```output
t=2.5  wrong on 0.167 of examples
t=3.5  wrong on 0.167 of examples
t=4.5  wrong on 0.083 of examples
t=5.5  wrong on 0.167 of examples
learned threshold: 4.5
```

Nobody told the program that 4.5 was a good cut.

## And on new mail?

Suppose we know how mail is really generated (in life we never do). Then we can see the gap.

```python
rng = np.random.default_rng(0)
def mail(n):
    y = rng.integers(0, 2, n)
    return rng.poisson(np.where(y == 1, 6, 2)), y

x_new, y_new = mail(100_000)
print("error on the 12 examples:", round(float(empirical_risk(best)), 3))
print("error on fresh mail:     ", round(float(np.mean((x_new > best) != y_new)), 3))
```

```output
error on the 12 examples: 0.083
error on fresh mail:      0.168
```

```bench
id: rules-vs-learning
title: A hand-set rule versus a learned one
fallback: Set a spam threshold by hand or learn it, and compare accuracy on the examples and on fresh messages.
```

**Try this**

1. Set the threshold by hand, then press **Learn the threshold**.
2. Draw fresh samples several times.

## Reading the gap

The learned threshold errs on 0.083 of its own 12 examples and 0.168 of fresh mail, about twice as much. The threshold was chosen to suit those 12, including their accidents. With more examples the two figures would draw together.

## When to use it

Learning suits problems with many examples, patterns too intricate to write down, and some tolerance for error. If a short exact rule exists, such as computing tax from a table, write the rule.

Every family also carries assumptions about what patterns are likely, its **inductive bias**. A threshold assumes that more spammy words never make mail less spammy. Without some such assumption, examples say nothing about unseen cases.

## Practise

<details><summary>What is the difference between risk and empirical risk?</summary>
Risk is the expected loss on all future examples; empirical risk is the average on the examples in hand.
</details>

## Key terms

* **Hypothesis space:** the set of functions a learner can choose from.
* **Empirical risk:** average loss on the training examples.
* **Inductive bias:** assumptions that let a learner generalise.
