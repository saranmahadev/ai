An **exponent** says how many copies of a number to multiply together, and a **root** undoes it. Repeated multiplication is how things explode or vanish, in compound interest and in deep networks alike.

**You need:** [[Order of Operations and Properties]].

## The paper-folding picture

Fold a sheet and it has 2 layers, again and it has 4, then 8. Ten folds give 1,024. Each step multiplies, so a few steps produce numbers that adding would need thousands of steps to reach.

## Where the rules come from

2³ × 2² is (2·2·2)(2·2): five twos. So **powers of the same base add their exponents**. Every other rule keeps that one true.

| Rule | Why |
| --- | --- |
| aᵐ aⁿ = aᵐ⁺ⁿ | count the copies |
| aᵐ / aⁿ = aᵐ⁻ⁿ | copies cancel |
| (aᵐ)ⁿ = aᵐⁿ | n groups of m copies |
| a⁰ = 1 | so that a⁰ aⁿ = aⁿ (a ≠ 0) |
| a⁻ⁿ = 1/aⁿ | so that a⁻ⁿ aⁿ = a⁰ = 1 |
| a^(1/n) = ⁿ√a | so that (a^(1/n))ⁿ = a |

So 8^(2/3) means: cube root first (2), then square (4).

## Roots

√49 = 7 because 7 × 7 = 49. By convention √ means the non-negative root, although x² = 49 has two solutions, 7 and −7. A negative number has no real square root.

## Repeated multiplication gets away from you

```python
for factor in (0.9, 1.0, 1.1):
    print(f"{factor}: after 10 steps {factor ** 10:8.3f}   after 100 steps {factor ** 100:12.5g}")
```

```output
0.9: after 10 steps    0.349   after 100 steps   2.6561e-05
1.0: after 10 steps    1.000   after 100 steps            1
1.1: after 10 steps    2.594   after 100 steps        13781
```

![Curves of 1.1, 1.0 and 0.9 raised to the power n for n up to 30: one climbs steeply, one stays flat, one decays toward zero.](_figures/powers.svg)

A factor only 10% away from 1 changes by a factor of more than ten thousand, or less than one ten-thousandth, over 100 steps. In a deep network a signal is multiplied layer after layer, which is why training can suffer **vanishing** or **exploding gradients**, and why so much design effort goes into keeping the factor near 1.

## Counting possibilities

Each independent choice multiplies. Eight yes/no switches give 2⁸ = 256 settings.

```python
print(2 ** 8, 2 ** 10, 2 ** 20)
print("digits in 256 ** 784:", len(str(256 ** 784)))
```

```output
256 1024 1048576
digits in 256 ** 784: 1889
```

The second number is the count of possible 28 × 28 grey images, one that runs to nearly two thousand digits. No dataset samples more than a vanishing sliver of them, so a model has to generalise.

## Quick check

<details><summary>What is (a²)³ × a⁻⁴?</summary>
a⁶ × a⁻⁴ = a².
</details>

<details><summary>How many bits are needed to give 1,000 items different codes?</summary>
10, because 2⁹ = 512 is too few and 2¹⁰ = 1,024 is enough.
</details>

## Key terms

* **Base and exponent:** in aⁿ, a is the base and n the exponent.
* **Root:** the inverse of a power.
