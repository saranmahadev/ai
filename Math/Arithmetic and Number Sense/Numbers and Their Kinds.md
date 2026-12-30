Numbers come in nested families: **natural** numbers for counting, **integers** that add zero and negatives, **rational** numbers that are fractions, and **real** numbers that fill the whole line. Knowing which family a quantity belongs to tells you what you can sensibly do with it.

## Four families

![Nested boxes: natural numbers inside integers inside rational numbers inside real numbers, with an example of what each adds.](_figures/number-families.svg)

| Family | Symbol | Contains | New ability |
| --- | --- | --- | --- |
| Natural | ℕ | 1, 2, 3, … | counting |
| Integer | ℤ | …, −2, −1, 0, 1, 2, … | subtraction always works |
| Rational | ℚ | p/q with integers p and q, q ≠ 0 | division (except by zero) always works |
| Real | ℝ | every point on the number line | lengths like √2 and π have names |

Each family answers a question the previous one could not: 3 − 5 has no natural answer, and 3 ÷ 5 has no integer answer. (Some books count 0 as natural. This site says so when it matters.)

## Rational or irrational

A rational number's decimal either stops (3/4 = 0.75) or repeats for ever (1/3 = 0.333…). An irrational number's decimal does neither.

A family is about what a number **is**, not how it is written: √9 equals 3, a natural number.

## Why √2 is not a fraction

This is one of the oldest proofs, and a good first one to follow. Suppose √2 = p/q, with the fraction already in lowest terms.

1. Squaring gives 2 = p²/q², so p² = 2q².
2. So p² is even, and therefore p is even (an odd number squared is odd). Write p = 2k.
3. Then 4k² = 2q², so q² = 2k², and q is even too.
4. Both even contradicts "lowest terms".

So no such fraction exists.

## What the proof does

It assumes the thing exists and follows the consequences until they clash with the assumption. This is **proof by contradiction**, and it lets you show that something is impossible without checking infinitely many fractions.

## What a computer stores

```python
from fractions import Fraction
print(0.1 + 0.2, 0.1 + 0.2 == 0.3)
print(Fraction(1, 10) + Fraction(2, 10) == Fraction(3, 10))
print(Fraction(0.1))
```

```output
0.30000000000000004 False
True
3602879701896397/36028797018963968
```

A computer's usual decimals (**floating point**) are a finite set of fractions whose bottom is a power of two. One tenth is not among them, so it stores the nearest one. This is why you compare decimals with a tolerance, not with `==`. The Numerical Computing chapter returns to this in [[Floating Point]].

## In AI

* **Counts** (words, pixels) are integers.
* **Weights** are real numbers in the mathematics and rationals in the machine.
* **Category codes** look like integers but are names: the average of "cat = 1" and "bird = 3" is not "dog = 2".

## Quick check

<details><summary>Which family is the smallest that contains −8/4?</summary>
Integers: it equals −2.
</details>

<details><summary>Is 0.999… (nines for ever) less than 1?</summary>
No, they are the same number. One third is 0.333…, and three times it is both 0.999… and 1.
</details>

## Key terms

* **Integer:** a whole number, positive, negative or zero.
* **Rational number:** a number expressible as a fraction of integers.
* **Irrational number:** a real number that is not rational.
