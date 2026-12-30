Two formulas that are equal on paper can behave very differently in a computer. A **stable** one does not magnify rounding errors. Most of the fixes used in machine learning are a few simple rewrites.

**You need:** [[Floating Point]], [[Overflow and Underflow]] and [[Exponential and Logarithmic Functions]].

## Softmax: subtract the maximum

Multiplying top and bottom by e^(−m) changes nothing on paper and keeps every exponent at most zero.

```python
import numpy as np
def softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()
print(np.round(softmax(np.array([1000.0, 1001.0])), 4))
```

```output
[0.2689 0.7311]
```

## Same answer, safer route

e raised to 1001 is too large to store, but the difference between two scores of 1000 and 1001 is just 1. Shifting by the largest keeps the arithmetic among small numbers.

## Log-sum-exp

$$\log\sum_i e^{z_i} = m + \log\sum_i e^{z_i - m}$$

```python
def logsumexp(z):
    m = z.max()
    return m + np.log(np.exp(z - m).sum())
print(round(float(logsumexp(np.array([-1000.0, -1001.0]))), 4))
```

```output
-999.6867
```

## Catastrophic cancellation

Subtracting nearly equal numbers throws away the digits they share and leaves mostly rounding error.

```python
import math
x = 1e-8
print((1 - math.cos(x)) / x ** 2)                 # true value is very close to 0.5
print(2 * math.sin(x / 2) ** 2 / x ** 2)          # the same quantity, no subtraction
```

```output
0.0
0.5
```

```python
for x in (1e-10, 1e-17):
    print(math.log(1 + x), math.log1p(x))
```

```output
1.000000082690371e-10 9.999999999500001e-11
0.0 1e-17
```

Use the library's `log1p`, `expm1` and `logaddexp`.

## A variance that goes wrong

E[x²] − (E[x])² is correct and unstable.

```python
x = np.array([100_000_000.0, 100_000_001.0, 100_000_002.0])
print(np.mean(x ** 2) - np.mean(x) ** 2, np.mean((x - x.mean()) ** 2))
```

```output
2.0 0.6666666666666666
```

## Losses from scores

Binary cross-entropy straight from the score z, with no probability in between:

$$\max(z,0) - z y + \log\left(1 + e^{-|z|}\right)$$

```python
def bce(z, y): return max(z, 0) - z * y + math.log1p(math.exp(-abs(z)))
print(bce(100.0, 0), bce(-100.0, 1), round(bce(0.0, 1), 4))
```

```output
100.0 100.0 0.6931
```

Frameworks provide "with logits" versions for this reason. Passing them probabilities is a common bug.

Adding many numbers has its own tricks: [[Accurate Sums]].

## Practise

<details><summary>Why add a tiny ε inside a logarithm or a denominator, and what is the risk?</summary>
It avoids log 0 and division by zero, but it changes the value, and too large an ε biases results.
</details>

## Key terms

* **Stable:** errors do not grow out of proportion.
* **Catastrophic cancellation:** loss of accuracy from subtracting close numbers.
