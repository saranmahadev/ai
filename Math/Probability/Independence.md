A and B are **independent** when learning one does not change the probability of the other: P(A | B) = P(A), or equivalently P(A and B) = P(A) P(B).

**You need:** [[Conditional Probability]] and [[Probability Rules]].

## Check it, do not assume it

```python
from itertools import product
from fractions import Fraction

space = list(product(range(1, 7), repeat=2))
def P(event): return Fraction(sum(event(a, b) for a, b in space), len(space))

A = lambda a, b: a % 2 == 0            # first die even
B = lambda a, b: a + b == 7
C = lambda a, b: a + b == 8
for name, E in (("sum 7", B), ("sum 8", C)):
    both = P(lambda a, b: A(a, b) and E(a, b))
    print(name, both, P(A) * P(E), both == P(A) * P(E))
```

```output
sum 7 1/12 1/12 True
sum 8 1/12 5/72 False
```

Whether the sum is 7 says nothing about the first die. A sum of 8 does.

## Why multiply

Half the time the first coin is heads. Among those times, half the second coin is heads, because it takes no notice of the first. Half of a half is a quarter.

## Not the same as exclusive

Exclusive events cannot happen together, so learning one tells you a great deal about the other: it did not happen.

## Conditional independence

Two things can be dependent overall and independent once a third is known. Ice cream sales and drownings move together; given the temperature, they need not. **Naive Bayes** assumes words are independent given the class of a message: false, yet often good enough.

## Where the assumption hurts

If one component fails with probability 0.01, two independent ones both fail with 0.0001. If they share a power supply, the true figure can be near 0.01. Multiplying correlated risks is how "one in a million" events happen often.

## Practise

<details><summary>A fair coin has come up heads five times. Is tails now more likely?</summary>
No. The flips are independent: it is still one half.
</details>

## Key terms

* **Independent:** the joint probability is the product.
* **Conditionally independent:** independent once something else is known.
