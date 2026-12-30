**Counting** finds how many ways something can happen without listing them. Do this **and then** that: multiply. Do this **or** that: add, and subtract any overlap.

**You need:** [[Sets and Operations]] and [[Exponents and Roots]].

## Multiply and add

3 shirts and 4 pairs of trousers make 3 × 4 = 12 outfits. 5 teas or 3 coffees make 5 + 3 = 8 choices of one drink. A choice from n options made k times gives nᵏ.

```python
from itertools import product
outfits = list(product(["red", "blue", "grey"], ["jeans", "chinos", "shorts", "suit"]))
print(len(outfits), outfits[:3])
print("3 letters then 2 digits:", 26 ** 3 * 10 ** 2)
```

```output
12 [('red', 'jeans'), ('red', 'chinos'), ('red', 'shorts')]
3 letters then 2 digits: 1757600
```

## The tree picture

Draw a branch for each shirt, and from each a branch for each pair of trousers. The number of ends is the number of outfits, 3 × 4. Multiplication is counting the ends of such a tree without drawing it.

## Overlap

Numbers from 1 to 20 divisible by 2 or 3: 10 + 6 − 3 = 13, because 6, 12 and 18 were counted twice.

## Count the opposite

"At least one" is often easier as "all, minus none". How many 8-character passwords of letters and digits contain at least one digit?

```python
total, no_digit = 36 ** 8, 26 ** 8
print(total - no_digit, f"{(total - no_digit) / total:.1%}")
```

```output
2612282842880 92.6%
```

## The birthday surprise

With 23 people, is there likely to be a shared birthday? Count the ways all can differ: 365 × 364 × … and divide by 365ⁿ.

```python
def shared(people, days=365):
    distinct = 1.0
    for i in range(people):
        distinct *= (days - i) / days
    return 1 - distinct

for n in (10, 23, 50):
    print(n, f"{shared(n):.3f}")
```

```output
10 0.117
23 0.507
50 0.970
```

23 people make 253 **pairs**, and each pair is a chance to match. The same effect makes collisions in hash codes appear far sooner than intuition expects.

## Why it matters

The count of possibilities says whether trying everything is possible. A model with 20 on/off settings has about a million combinations. With 100 it has about 10³⁰.

## Practise

<details><summary>How many 4-bit strings contain at least one 1?</summary>
16 − 1 = 15.
</details>

## Key terms

* **Multiplication rule:** independent steps multiply.
* **Inclusion and exclusion:** add the sizes, subtract the overlap.
