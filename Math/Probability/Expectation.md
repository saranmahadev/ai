The **expectation** E[X] is the average of a random variable, each value weighted by its probability. It is the long-run average and the balance point of the distribution.

**You need:** [[Random Variables]] and [[Sums and Products]].

## The definition

$$E[X] = \sum_x x\,P(X = x)$$

with an integral of x f(x) for a continuous variable. A die: (1 + 2 + … + 6)/6 = 3.5, a value it never shows.

The expectation of a function needs no new distribution: E[g(X)] = Σ g(x) P(X = x).

## The long-run average

Play a game many times and divide your total winnings by the number of plays. That settles towards the expectation, even though no single play need pay exactly that.

## Linearity, the most useful rule

$$E[aX + bY + c] = a\,E[X] + b\,E[Y] + c$$

For the proof, split the sum over joint outcomes: Σ (x + y) P(x, y) = Σ x P(x, y) + Σ y P(x, y). Summing P(x, y) over y gives P(x), so the first part is E[X]. **Independence is never used.**

## Indicators plus linearity

n people put their hats in a box and draw at random. How many get their own back, on average? Each has chance 1/n, and there are n of them: the answer is 1, for any n, although the events are dependent.

```python
import numpy as np
rng = np.random.default_rng(0)
for n in (3, 10, 100):
    matches = [np.sum(rng.permutation(n) == np.arange(n)) for _ in range(20_000)]
    print(n, round(float(np.mean(matches)), 3))
```

```output
3 0.995
10 0.999
100 1.001
```

## What it does not say

E[g(X)] is usually not g(E[X]). For a convex g it is at least as large ([[Jensen's Inequality]]).

```python
x = np.array([1.0, 2, 3, 4, 5, 6])
print(round(float(np.mean(x ** 2)), 4), float(np.mean(x) ** 2))
```

```output
15.1667 12.25
```

And an average can hide what matters: a small chance of a huge loss may leave the expectation looking fine. Some distributions have no expectation at all ([[Law of Large Numbers]]).

## In AI

A loss is an expectation over data, which we can only estimate by averaging a sample. In reinforcement learning, a value is an expected total reward.

## Practise

<details><summary>A ticket costs 2 and wins 100 with probability 0.01. What is the expected gain?</summary>
0.01 × 100 − 2 = −1.
</details>

## Key terms

* **Expectation:** the probability-weighted average.
* **Linearity:** expectations of sums add.
