**P(A | B)**, "the probability of A given B", is the probability of A once you know B happened. The world shrinks to B, and you ask what share of it is also A.

**You need:** [[Probability Rules]] and [[Events and Sample Spaces]].

## The definition

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}, \qquad P(B) > 0$$

Rearranged, it is the **product rule**: P(A and B) = P(B) P(A | B). Chained:

$$P(A, B, C) = P(A)\,P(B \mid A)\,P(C \mid A, B)$$

A language model uses exactly this: the probability of a sentence is the product of the probability of each word given those before it.

## Shrinking the world

You hear the two dice total at least 10. Only 6 of the 36 outcomes remain possible. Every question is now asked among those six, which is what dividing by P(B) does.

## Counting inside the smaller world

```python
from itertools import product

pairs = list(product(range(1, 7), repeat=2))
given = [p for p in pairs if sum(p) >= 10]
both = [p for p in given if 6 in p]
print(len(given), len(both), round(len(both) / len(given), 4))

has_six = [p for p in pairs if 6 in p]
print(len(has_six), round(len(both) / len(has_six), 4))
```

```output
6 5 0.8333
11 0.4545
```

P(a six | sum at least 10) and P(sum at least 10 | a six) are very different. Swapping them is one of the most common errors in reasoning about evidence.

## Cut the world into cases

If B1, B2, … are exclusive and cover everything, then (the **law of total probability**)

$$P(A) = \sum_i P(A \mid B_i)\,P(B_i)$$

A factory: machine 1 makes 60% of parts with 1% defects, machine 2 makes 40% with 4%.

```python
print(round(0.6 * 0.01 + 0.4 * 0.04, 4))
```

```output
0.022
```

## Practise

<details><summary>Two cards are drawn without replacement. What is the chance both are aces?</summary>
4/52 × 3/51 = 1/221.
</details>

## Key terms

* **Conditional probability:** probability within the cases where something is known.
* **Law of total probability:** an average over exclusive cases.
