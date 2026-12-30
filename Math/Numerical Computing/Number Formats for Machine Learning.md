Training and running models moves billions of numbers. Smaller formats use less memory and run faster, at the cost of range or precision.

**You need:** [[Floating Point]] and [[Overflow and Underflow]].

## The formats

![Bit layouts of float32, float16, bfloat16 and an 8-bit format, divided into sign, exponent and fraction.](_figures/formats.svg)

**Exponent bits set the range; fraction bits set the precision.**

| Format | Bits (sign, exponent, fraction) | Largest | Notes |
| --- | --- | --- | --- |
| float32 | 1, 8, 23 | 3.4 × 10³⁸ | the usual reference |
| float16 | 1, 5, 10 | 65,504 | overflows and underflows easily |
| bfloat16 | 1, 8, 7 | 3.4 × 10³⁸ | float32's range, about 2–3 digits |
| FP8 E4M3 | 1, 4, 3 | 448 | more precision |
| FP8 E5M2 | 1, 5, 2 | 57,344 | more range |
| int8 | integer | 127 | needs a scale factor |

## See the difference

NumPy has no bfloat16, but rounding a float32 to 8 significant bits imitates it.

```python
import numpy as np

def to_bfloat16(x):
    m, e = np.frexp(np.asarray(x, dtype=np.float32))
    return np.ldexp(np.round(m * 256) / 256, e)

for x in (3.14159265, 70_000.0, 1e-8):
    with np.errstate(over="ignore"):
        half = np.float16(x)
    print(f"{x:<12g} float16 {float(half):<10g} bfloat16 {float(to_bfloat16(x)):g}")
```

```output
3.14159      float16 3.14062    bfloat16 3.14062
70000        float16 inf        bfloat16 70144
1e-08        float16 0          bfloat16 1.00117e-08
```

float16 loses both the large and the tiny value; bfloat16 keeps their sizes and drops digits.

## Range against precision

With a fixed number of bits you choose how to spend them. More exponent bits reach further; more fraction bits distinguish finer differences. Training cares most about reach, so bfloat16 keeps the exponent.

## Mixed precision

Keep the master weights and running sums in float32, and do the heavy matrix multiplications in 16 bits. With float16, small gradients would underflow, so the loss is multiplied by a large factor before the backward pass and the gradients divided by it afterwards (**loss scaling**).

```python
grad = 1e-8
scale = 65536.0
print(float(np.float16(grad)), float(np.float32(np.float16(grad * scale)) / scale))
```

```output
0.0 9.997165761888027e-09
```

bfloat16, with float32's range, usually needs no scaling.

## Small updates vanish

An update far smaller than a weight's spacing changes nothing.

```python
w, step = 1.0, 1e-4
print(float(np.float16(w) + np.float16(step)), float(to_bfloat16(w + step)), float(np.float32(w) + np.float32(step)))
```

```output
1.0 1.0 1.000100016593933
```

## Integers for inference

Store each value as round(x/s), with s a scale.

```python
x = np.array([-1.7, 0.004, 0.31, 2.4])
s = np.abs(x).max() / 127
q = np.round(x / s).astype(np.int8)
print(q, np.round(q * s, 4))
```

```output
[-90   0  16 127] [-1.7008  0.      0.3024  2.4   ]
```

The small value becomes zero: one large number sets the scale for all. See [[Deep Learning]] for quantisation and mixed-precision training in practice.

## Memory

```python
for name, bytes_each in (("float32", 4), ("bfloat16", 2), ("int8", 1)):
    print(f"{name:9} 7 billion parameters: {7e9 * bytes_each / 1e9:.0f} GB")
```

```output
float32   7 billion parameters: 28 GB
bfloat16  7 billion parameters: 14 GB
int8      7 billion parameters: 7 GB
```

## Sources

* Paulius Micikevicius and others, [Mixed precision training](https://arxiv.org/abs/1710.03740), 2017.
* Paulius Micikevicius and others, [FP8 formats for deep learning](https://arxiv.org/abs/2209.05433), 2022.

## Practise

<details><summary>Which needs loss scaling, float16 or bfloat16, and why?</summary>
float16: its narrow exponent range lets small gradients underflow.
</details>

## Key terms

* **bfloat16:** 16 bits with float32's exponent.
* **Loss scaling:** multiplying the loss so that gradients stay representable.
