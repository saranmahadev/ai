A **logarithm** answers "to what power must I raise this base to get that number?" log₂ 8 = 3 because 2³ = 8. It turns multiplication into addition and squeezes huge ranges into small ones.

**You need:** [[Exponents and Roots]] and [[Scientific Notation and Scale]].

## Counting doublings

Start at 1 and double: 2, 4, 8, 16, 32. Reaching 32 takes five doublings, so log₂ 32 = 5. A million is about 20 doublings, a billion about 30.

log_b(x) = y means b^y = x. Three bases cover almost everything:

| Base | Written | Used for |
| --- | --- | --- |
| 2 | log₂ | bits, doublings, tree depth |
| e ≈ 2.718 | ln | calculus and almost all ML formulas |
| 10 | log₁₀ | orders of magnitude |

In maths papers and most code, a bare `log` usually means the natural log.

## The rules, and why

Because exponents add when numbers multiply:

| Rule | Example |
| --- | --- |
| log(ab) = log a + log b | log₂(8 × 4) = 3 + 2 |
| log(a/b) = log a − log b | log₂(32/4) = 5 − 2 |
| log(aⁿ) = n log a | log₂(8²) = 6 |
| log_b x = ln x / ln b | changes the base |

There is **no** rule for log(a + b).

```python
import math
print(math.log2(8 * 4), math.log2(8) + math.log2(4))
print(round(math.log(1000) / math.log(2), 3), round(math.log2(1000), 3))
for x in (1000, 1, 0.5, 0.001):
    print(f"ln({x}) = {math.log(x):7.3f}")
```

```output
5.0 5.0
9.966 9.966
ln(1000) =   6.908
ln(1) =   0.000
ln(0.5) =  -0.693
ln(0.001) =  -6.908
```

log 1 is 0, numbers below 1 have negative logs, and zero or negative numbers have no real log.

## Why multiplication becomes addition

8 is three doublings and 4 is two, so 8 × 4 is five doublings, which is 32. Counting the doublings turns the product into a sum.

## Linear and log scales

```bench
id: log-mirror
title: Logarithm and exponent as mirrors
fallback: A slider picks a number; the bench shows how many doublings reach it, the matching logarithm in several bases, and a plot on a linear and a logarithmic axis.
```

**Try this**

1. Move to 8, 16 and 1,024, and read the number of doublings.
2. Switch the base between 2, 10 and e. By what factor do the answers differ?
3. Turn on the logarithmic axis. What happens to the curve?
4. Try a number below 1.

**What you should notice:** equal *ratios* become equal *steps*. On a log axis exponential growth is a straight line, which is why training losses and model sizes are often plotted that way.

## In AI

[[Working with Log Probabilities]] shows the most important use: keeping tiny probabilities usable. Logarithms also define information (see [[Surprise and Information]]) and cross-entropy loss (see [[Cross-Entropy]]).

## Quick check

<details><summary>What is log₂(1/16)?</summary>
−4, since 2⁻⁴ = 1/16.
</details>

<details><summary>A binary search halves a list of a million items each step. How many steps at most?</summary>
About 20, the base-2 log of a million.
</details>

## Key terms

* **Logarithm:** the exponent that produces a given number from a given base.
* **Natural logarithm:** the logarithm to base e, written ln.
