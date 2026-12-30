A **random variable** is a number decided by chance: a rule that gives each outcome a value. It lets us average, compare and compute, instead of only naming events.

**You need:** [[Events and Sample Spaces]] and [[Functions]].

## A function of the outcome

With two dice, X = the sum is a function from 36 pairs to the numbers 2 to 12. "X = 7" is just the event made of the pairs that map to 7.

## Its distribution

The **distribution** lists the probability of each value. For a **discrete** variable this is the probability mass function, and the values add to 1. The **cumulative distribution** F(x) = P(X ≤ x) works for every kind of variable.

```python
from itertools import product
from collections import Counter

counts = Counter(a + b for a, b in product(range(1, 7), repeat=2))
running = 0
for x in range(2, 8):
    running += counts[x]
    print(x, f"P(X={x}) = {counts[x] / 36:.3f}   P(X<={x}) = {running / 36:.3f}")
```

```output
2 P(X=2) = 0.028   P(X<=2) = 0.028
3 P(X=3) = 0.056   P(X<=3) = 0.083
4 P(X=4) = 0.083   P(X<=4) = 0.167
5 P(X=5) = 0.111   P(X<=5) = 0.278
6 P(X=6) = 0.139   P(X<=6) = 0.417
7 P(X=7) = 0.167   P(X<=7) = 0.583
```

## Why put numbers on outcomes

You cannot average "heads, tails, heads". You can average 1, 0, 1. Turning outcomes into numbers is what makes means, spreads and sums available.

## Indicators

The variable that is 1 when an event happens and 0 otherwise is its **indicator**. Its average is the probability of the event. This small device turns counting problems into sums.

## Simulating one

```python
import numpy as np
rng = np.random.default_rng(1)
rolls = rng.integers(1, 7, size=(100_000, 2)).sum(axis=1)
print(round(float(np.mean(rolls == 7)), 4), round(6 / 36, 4))
```

```output
0.1662 0.1667
```

## Practise

<details><summary>X is the number of heads in two fair flips. Give its distribution.</summary>
0, 1, 2 with probabilities 1/4, 1/2, 1/4.
</details>

## Key terms

* **Random variable:** a numerical function of the outcome.
* **Cumulative distribution:** P(X ≤ x).
* **Indicator:** 1 if an event happens, else 0.
