The **limit** of f(x) as x approaches a is the value f gets close to, whether or not f is defined at a. It is how calculus talks about "as close as you like" without dividing by zero.

**You need:** [[Functions]] and [[Rate of Change]].

## Approach, do not arrive

(x² − 1)/(x − 1) is undefined at 1. Nearby it equals x + 1, so it approaches 2.

```python
f = lambda x: (x * x - 1) / (x - 1)
for x in (0.9, 0.99, 0.999, 1.001, 1.01):
    print(x, round(f(x), 6))
```

```output
0.9 1.9
0.99 1.99
0.999 1.999
1.001 2.001
1.01 2.01
```

## Why not just substitute

Putting x = 1 into (x² − 1)/(x − 1) gives 0/0, which says nothing. The limit asks a better question: where are the values heading as x gets near? That is exactly the situation in the definition of a derivative.

## Making "close" precise

f(x) → L as x → a means: however small a margin ε you name around L, there is a distance δ such that every x within δ of a (other than a) gives f(x) within ε of L. A challenge and a reply.

## When there is no limit

* The two sides disagree: a step from 0 to 1.
* The values grow without bound: 1/x² near 0.
* The values never settle: sin(1/x) near 0.

## Limits the rest of the course uses

| Limit | Value |
| --- | --- |
| (eʰ − 1)/h as h → 0 | 1 |
| sin h / h as h → 0 | 1 |
| (1 + 1/n)ⁿ as n → ∞ | e |

```python
from math import exp, sin
for h in (0.1, 0.001, 0.00001):
    print(h, round((exp(h) - 1) / h, 6), round(sin(h) / h, 9))
```

```output
0.1 1.051709 0.998334166
0.001 1.0005 0.999999833
1e-05 1.000005 1.0
```

## A computer cannot take a limit

Making h ever smaller eventually makes things worse, because the subtraction loses digits.

```python
for h in (1e-4, 1e-8, 1e-12, 1e-16):
    print(f"h={h:.0e}  {(exp(h) - 1) / h:.6f}")
```

```output
h=1e-04  1.000050
h=1e-08  1.000000
h=1e-12  1.000089
h=1e-16  0.000000
```

## Practise

<details><summary>What is the limit of (x² − 9)/(x − 3) at 3?</summary>
6.
</details>

## Key terms

* **Limit:** the value approached.
* **One-sided limit:** approaching from only above or below.
