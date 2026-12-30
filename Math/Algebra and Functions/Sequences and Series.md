A **sequence** is an ordered list of numbers following a rule, and a **series** is its running total. Two kinds matter most: **arithmetic** (add a fixed step) and **geometric** (multiply by a fixed ratio).

**You need:** [[Equations and Solving]] and [[Exponents and Roots]].

## The two kinds

| | Arithmetic | Geometric |
| --- | --- | --- |
| Rule | add d | multiply by r |
| Example | 3, 7, 11, 15 | 2, 6, 18, 54 |
| n-th term | a₁ + (n − 1)d | a₁ rⁿ⁻¹ |
| Sum of n terms | n(a₁ + aₙ)/2 | a₁(rⁿ − 1)/(r − 1), for r ≠ 1 |

A rule that uses earlier terms, such as "each term is the sum of the two before", is a **recurrence**.

## Why the geometric sum works

Write S = 1 + r + r² + … + rⁿ⁻¹ and multiply by r: rS = r + … + rⁿ. Subtract, and everything cancels except the ends: rS − S = rⁿ − 1.

If |r| < 1, then rⁿ shrinks to nothing, and the endless sum settles at 1/(1 − r).

```python
for r in (0.5, 0.9, 1.1):
    totals = [sum(r ** k for k in range(n)) for n in (10, 50, 200)]
    limit = f"limit {1 / (1 - r):.1f}" if r < 1 else "no limit"
    print(f"r = {r}: {[round(t, 2) for t in totals]}  {limit}")
```

```output
r = 0.5: [2.0, 2.0, 2.0]  limit 2.0
r = 0.9: [6.51, 9.95, 10.0]  limit 10.0
r = 1.1: [15.94, 1163.91, 1899052754.6]  no limit
```

## Seeing an endless sum stop

Walk half way to a wall, then half the remainder, and so on. The steps never end, yet the total never passes the whole distance. With ratio 0.5 the terms 1, 0.5, 0.25, … add towards 2.

## Where this shows up

**Discounting.** In reinforcement learning a reward k steps ahead is worth γᵏ as much as one now. A reward of 1 every step for ever is worth 1/(1 − γ): with γ = 0.99, that is 100. So 1/(1 − γ) is a rough measure of how far ahead the agent looks.

**Running averages.** Optimisers such as Adam keep average = β × average + (1 − β) × new. Unrolled, that is a geometric sequence of weights, so old values fade.

```python
average, beta = 0.0, 0.9
for value in [10, 10, 10, 10, 10, 10]:
    average = beta * average + (1 - beta) * value
    print(round(average, 2), end="  ")
print()
```

```output
1.0  1.9  2.71  3.44  4.1  4.69
```

The average starts far below 10 because it began at zero. Adam divides by 1 − βᵗ to correct exactly this.

## Practise

<details><summary>What is the 20th term of 5, 8, 11, …?</summary>
5 + 19 × 3 = 62.
</details>

<details><summary>Sum 1 + 1/3 + 1/9 + … for ever.</summary>
1/(1 − 1/3) = 1.5.
</details>

## Key terms

* **Recurrence:** a rule giving each term from earlier ones.
* **Geometric series:** a sum whose terms change by a constant ratio.
* **Converge:** to settle towards a limit.
