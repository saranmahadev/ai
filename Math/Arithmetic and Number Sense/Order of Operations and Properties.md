`2 + 3 × 4` has one answer because everyone agrees on an **order of operations**. A few **properties** say which rearrangements are always safe, and they are what let you simplify formulas and speed up code.

**You need:** [[Fractions, Ratios and Percentages]].

## Why there must be a rule

Read left to right, 2 + 3 × 4 gives 20; multiplying first gives 14. Neither is forced by nature. The convention exists so that one written formula means one number to everyone, including a compiler.

## The order

1. Parentheses, innermost first.
2. Powers and roots.
3. Multiplication and division, left to right.
4. Addition and subtraction, left to right.

A fraction bar and a root sign act as hidden parentheses: (a + b)/c needs them when typed on one line.

```python
print(2 + 3 * 4, (2 + 3) * 4)
print(10 - 4 - 3, 8 / 2 * 4)
print(-3 ** 2, (-3) ** 2)
print(2 ** 3 ** 2, (2 ** 3) ** 2)
```

```output
14 20
3 16.0
-9 9
512 64
```

The last two lines hold the usual surprises. The power binds before the minus sign, so −3² is −9. And a tower of powers is read from the **top down**: 2^3^2 is 2⁹.

## The properties

| Property | Addition | Multiplication |
| --- | --- | --- |
| Commutative (swap) | a + b = b + a | ab = ba |
| Associative (regroup) | (a + b) + c = a + (b + c) | (ab)c = a(bc) |

**Distributive** joins them: a(b + c) = ab + ac. Read left to right it expands, right to left it factors.

Subtraction and division have neither property. Nor does the multiplication of matrices commute, which you will meet in Linear Algebra.

## Why the properties matter to a computer

Factoring saves work. These two give the same result, but the second does one multiplication instead of three:

```python
w, x = 3, [4, 5, 6]
print(w * x[0] + w * x[1] + w * x[2], w * (x[0] + x[1] + x[2]))
```

```output
45 45
```

Regrouping is exact for true numbers, but only **nearly** true for a computer's decimals:

```python
print((0.1 + 0.2) + 0.3 == 0.1 + (0.2 + 0.3))
print((1e16 + 1.0) - 1e16, (1e16 - 1e16) + 1.0)
```

```output
False
0.0 1.0
```

In the second line, adding 1 to ten thousand million million is lost to rounding. So the order in which a machine adds millions of numbers can change the last digits, which is one reason two training runs may not match exactly.

## Quick check

<details><summary>Evaluate 3 + 4 × (2 + 1)² − 6 ÷ 3.</summary>
Parentheses 3, square 9, then 4 × 9 = 36 and 6 ÷ 3 = 2, giving 3 + 36 − 2 = 37.
</details>

<details><summary>Is (a + b)² equal to a² + b²?</summary>
No. It is a² + 2ab + b². With a = b = 1: 4, not 2.
</details>

## Key terms

* **Commutative:** order does not matter.
* **Associative:** grouping does not matter.
* **Distributive:** multiplying a sum equals the sum of the products.
