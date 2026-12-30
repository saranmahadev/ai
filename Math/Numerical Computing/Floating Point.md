Computers store real numbers in **floating point**: a fixed number of significant binary digits times a power of two. Almost every real number is rounded, and knowing how explains many strange results.

**You need:** [[Numbers and Their Kinds]], [[Scientific Notation and Scale]] and [[Rounding, Absolute Value and Modulo]].

## The layout

A number is sign × 1.fraction × 2^exponent. The IEEE 754 standard fixes the sizes:

| Format | Sign | Exponent | Fraction | About |
| --- | --- | --- | --- | --- |
| float64 (Python's float) | 1 | 11 | 52 | 16 digits |
| float32 | 1 | 8 | 23 | 7 digits |

## Scientific notation in binary

Keep a fixed number of significant digits and an exponent, as in 1.2345 × 10³. The computer does the same with binary digits. What does not fit in the digits is rounded away.

## The famous surprise

0.1 in binary repeats forever, as 1/3 does in decimal, so what is stored is only near it.

```python
from decimal import Decimal
print(0.1 + 0.2, 0.1 + 0.2 == 0.3)
print(Decimal(0.1))
```

```output
0.30000000000000004 False
0.1000000000000000055511151231257827021181583404541015625
```

Compare with a tolerance, not with ==.

```python
import math
print(math.isclose(0.1 + 0.2, 0.3))
```

```output
True
```

## The gaps grow

![A number line on which the spacing between representable numbers doubles at each power of two.](_figures/spacing.svg)

The same number of digits is spread over each range between powers of two, so the spacing is proportional to the size.

```python
import numpy as np
for x in (1.0, 1000.0, 1e8):
    print(f"near {x:g}: float32 gap {float(np.spacing(np.float32(x))):.3g}   float64 gap {np.spacing(x):.3g}")
print(np.float32(1e8) + np.float32(1.0) == np.float32(1e8))
print(np.float32(16_777_216) + np.float32(1))
```

```output
near 1: float32 gap 1.19e-07   float64 gap 2.22e-16
near 1000: float32 gap 6.1e-05   float64 gap 1.14e-13
near 1e+08: float32 gap 8   float64 gap 1.49e-08
True
1.6777216e+07
```

Above 2²⁴, float32 cannot count by ones. A step counter or a running sum kept in float32 silently stops moving.

```bench
id: precision-zoom
title: How finely can numbers be told apart?
fallback: Choose a size and see the spacing between neighbouring representable numbers there.
```

## Errors add up

In 1991 a Patriot missile battery kept time by counting tenths of a second with a truncated 0.1. After about 100 hours the error was about a third of a second, and it failed to intercept a missile.

```python
tenth = int(0.1 * 2 ** 23) / 2 ** 23                  # 0.1 chopped to 23 binary places
print(f"{(0.1 - tenth) * 100 * 3600 * 10:.3f} seconds after 100 hours")
```

```output
0.343 seconds after 100 hours
```

## Special values

**inf** for overflow, **nan** for undefined results. nan is not equal even to itself.

```python
nan = float("nan")
print(nan == nan, math.isnan(nan), float("inf") - float("inf"))
```

```output
False True nan
```

## Practise

<details><summary>Is every integer exact in float64?</summary>
Only up to 2⁵³ in size.
</details>

## Key terms

* **Machine epsilon:** the gap between 1 and the next number.
* **Rounding error:** the difference between a value and its stored form.
