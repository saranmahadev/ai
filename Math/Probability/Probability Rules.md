All of probability rests on three rules, set out by Kolmogorov in 1933. Everything else, including the shortcuts you actually use, follows from them.

**You need:** [[Events and Sample Spaces]] and [[Sets and Operations]].

## The three axioms

1. P(A) is never negative.
2. The whole sample space has probability 1.
3. For events that cannot both happen, P(A or B) = P(A) + P(B) (and likewise for any countable list).

## What follows

**Complement.** A and "not A" are exclusive and cover everything, so P(not A) = 1 − P(A).

**Inclusion–exclusion.** Adding P(A) and P(B) counts the overlap twice:

$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$

**Union bound.** Dropping the subtracted term gives P(A or B) ≤ P(A) + P(B). It holds even when you know nothing about how events overlap, and so appears all over the theory of learning.

## Area as a picture

Draw the sample space as a square of area 1 and events as regions. Probability is area. The rules then read as facts about area: areas are not negative, and non-overlapping areas add.

## "At least one" is easier backwards

The chance of at least one six in four rolls is 1 minus the chance of none.

```python
from itertools import product

rolls = list(product(range(1, 7), repeat=4))
direct = sum(6 in r for r in rolls) / len(rolls)
print(round(direct, 5), round(1 - (5 / 6) ** 4, 5))
```

```output
0.51775 0.51775
```

## The birthday problem

How likely is it that two of n people share a birthday? Count the chance that all differ.

```python
def shared(n, days=365):
    all_different = 1.0
    for k in range(n):
        all_different *= (days - k) / days
    return 1 - all_different

for n in (10, 23, 50):
    print(n, round(shared(n), 4))
```

```output
10 0.1169
23 0.5073
50 0.9704
```

With 23 people it is better than even, because there are 253 pairs. The same arithmetic says how soon random identifiers or hash codes collide.

## Practise

<details><summary>P(A) = 0.5, P(B) = 0.4, P(A or B) = 0.7. What is P(A and B)?</summary>
0.5 + 0.4 − 0.7 = 0.2.
</details>

## Key terms

* **Complement:** the event not happening.
* **Union bound:** the probability of any is at most the sum.
