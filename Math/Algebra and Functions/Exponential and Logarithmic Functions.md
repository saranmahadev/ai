An **exponential function** a·bᵗ multiplies by the same factor at every step, so it grows or decays ever faster in absolute terms. Its inverse, the **logarithm**, tells how many steps it took.

**You need:** [[Exponents and Roots]], [[Logarithms]] and [[Graphs and Transformations]].

## Adding against multiplying

A linear function adds the same amount each step. An exponential multiplies by the same factor. With b > 1 it grows; with 0 < b < 1 it decays toward zero without reaching it.

```python
for t in (0, 5, 10, 20, 40):
    print(f"t={t:2}  linear {100 + 10 * t:4}  exponential {100 * 1.1 ** t:8.1f}")
```

```output
t= 0  linear  100  exponential    100.0
t= 5  linear  150  exponential    161.1
t=10  linear  200  exponential    259.4
t=20  linear  300  exponential    672.7
t=40  linear  500  exponential   4525.9
```

## Reading the race

At step 5 the two are close, 150 and 161. By step 40 it is 500 against 4,526. Early on, exponential growth looks much like linear growth, which is why it is so often underestimated.

## The number e

(1 + 1/n)ⁿ approaches a limit as n grows: e ≈ 2.71828. eˣ is special because its slope at every point equals its height, which makes calculus with it simple. That is why formulas use eˣ and ln, though any base could be converted: bᵗ = e^(t ln b).

```python
from math import e, log
for n in (1, 10, 100, 100_000):
    print(n, round((1 + 1 / n) ** n, 5))
print("e =", round(e, 5))
print("doubling time at 5% a step:", round(log(2) / log(1.05), 1))
```

```output
1 2.0
10 2.59374
100 2.70481
100000 2.71827
e = 2.71828
doubling time at 5% a step: 14.2
```

## Jobs in a model

| Job | Formula | Why exponential |
| --- | --- | --- |
| Softmax | e^score / ∑ e^score | positive, and keeps the order of scores |
| Learning-rate decay | η₀ · kᵗ | shrinks smoothly, never negative |
| Cross-entropy | −ln p | undoes the exponential in softmax |
| Positional or time decay | e^(−t/τ) | recent things count most; τ sets how fast |

## Recognising one

On a log scale an exponential is a straight line, since ln(a·bᵗ) = ln a + t ln b. So you can read the factor from two points:

```python
errors = [0.80, 0.40, 0.20, 0.10]
ratios = [round(later / earlier, 2) for earlier, later in zip(errors, errors[1:])]
print(ratios)
```

```output
[0.5, 0.5, 0.5]
```

A constant ratio means exponential decay. Real training curves rarely stay exponential for long.

## Practise

<details><summary>A quantity halves every 4 steps. What is left after 12?</summary>
One eighth.
</details>

<details><summary>Solve e^(2x) = 10.</summary>
x = ln(10)/2 ≈ 1.151.
</details>

## Key terms

* **Exponential growth:** multiplication by a constant factor above 1 at each step.
* **Half-life:** the time taken to fall by half.
