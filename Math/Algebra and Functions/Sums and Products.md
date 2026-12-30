**∑** (sum) and **∏** (product) write a long addition or multiplication in one line. They are loops in symbols, and nearly every loss and score in machine learning is a ∑.

**You need:** [[Reading Math Notation]] and [[Sequences and Series]].

## Reading them

∑ over i from 1 to 4 of i² means: for each i from 1 to 4, compute i², and add. That is 1 + 4 + 9 + 16 = 30. ∏ does the same with multiplication; ∏ of i from 1 to 4 is 24, written 4! ("four factorial").

## Read it as a loop

The letter under the symbol is the loop variable, the numbers below and above its start and end, and what follows is the loop body. When a formula puzzles you, write out the first three terms by hand.

## Rules

| Rule | Why |
| --- | --- |
| ∑ c·xᵢ = c ∑ xᵢ | factor out the constant |
| ∑ (xᵢ + yᵢ) = ∑ xᵢ + ∑ yᵢ | reorder the additions |
| ∑ over i = 1…n of 1 = n | n ones |
| ∑ over i = 1…n of i = n(n + 1)/2 | pair first with last |
| log ∏ xᵢ = ∑ log xᵢ | logs turn products into sums |

What you may **not** do: ∑ xᵢyᵢ is not (∑ xᵢ)(∑ yᵢ).

```python
import math
x, y = [1, 2, 3], [4, 5, 6]
print(sum(i for i in range(1, 101)), 100 * 101 // 2)
print(sum(a * b for a, b in zip(x, y)), sum(x) * sum(y))
print(math.prod(range(1, 5)), math.factorial(4))
```

```output
5050 5050
32 90
24 24
```

## Double sums

A sum inside a sum is a loop inside a loop, one over rows and one over columns. For a finite table you can add in either order.

```python
table = [[1, 2, 3], [4, 5, 6]]
print(sum(sum(row) for row in table), sum(sum(column) for column in zip(*table)))
```

```output
21 21
```

## The sums you will meet most

| Name | Formula |
| --- | --- |
| Mean | (1/n) ∑ xᵢ |
| Mean squared error | (1/n) ∑ (yᵢ − ŷᵢ)² |
| Dot product | ∑ aᵢbᵢ (see [[Dot Product]]) |
| Cross-entropy | −∑ pᵢ log qᵢ |

A small fact worth proving once: deviations from the mean add to zero, because ∑ (xᵢ − x̄) = ∑ xᵢ − n x̄ = 0.

## Practise

<details><summary>Evaluate ∑ (2i + 1) for i from 1 to 5.</summary>
2 × 15 + 5 = 35.
</details>

<details><summary>How many multiplications does a double sum over an m × n table of products use?</summary>
m × n. Counting this is how the cost of a matrix operation is estimated.
</details>

## Key terms

* **Index:** the counter in a sum or product.
* **Factorial:** n! = 1 × 2 × … × n.
