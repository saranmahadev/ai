Probability starts by saying what can happen. The **sample space** is the set of all possible outcomes, and an **event** is any set of them. Get these right and most puzzles become counting.

**You need:** [[Sets and Operations]], [[Counting Rules]] and [[Fractions, Ratios and Percentages]].

## Outcomes and events

Rolling a die, the sample space is {1, 2, 3, 4, 5, 6}. "An even number" is the event {2, 4, 6}. Outcomes must be **exclusive** (only one happens) and **exhaustive** (one of them must).

## The first step of any puzzle

Write down what can happen before asking how likely anything is. Many wrong answers come from a sample space that lumps together outcomes of different likelihood, such as treating the 11 sums of two dice as equal.

## Equally likely outcomes

When symmetry makes every outcome equally likely,

$$P(A) = \frac{\text{outcomes in } A}{\text{outcomes in total}}$$

The condition matters. With two dice there are 11 possible sums but they are not equally likely. The 36 ordered pairs are.

```python
from itertools import product
from collections import Counter

pairs = list(product(range(1, 7), repeat=2))
sums = Counter(a + b for a, b in pairs)
print(len(pairs))
for total in (2, 7, 12):
    print(total, sums[total], round(sums[total] / 36, 4))
```

```output
36
2 1 0.0278
7 6 0.1667
12 1 0.0278
```

## Events combine like sets

| In words | As sets |
| --- | --- |
| A or B | union |
| A and B | intersection |
| not A | complement |

## What a probability means

A **frequentist** reads it as the long-run fraction of repetitions. A **Bayesian** reads it as a degree of belief, which also covers one-off events. Both obey the same rules.

## Practise

<details><summary>Two coins: is "one head" one third, since there are 0, 1 or 2 heads?</summary>
No. HH, HT, TH and TT are equally likely, so it is 2/4.
</details>

## Key terms

* **Sample space:** all possible outcomes.
* **Event:** a set of outcomes.
