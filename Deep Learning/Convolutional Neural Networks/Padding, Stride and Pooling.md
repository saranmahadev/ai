Three settings control the size of a layer's output: **padding** adds a border, **stride** skips positions, and **pooling** summarises small regions.

**You need:** [[The Convolution Operation]] and [[Filters, Feature Maps and Channels]].

## Why sizes matter

A shape that does not match is the most common error when building a network. Working it out by hand for each layer takes a minute and saves an afternoon.

## The size formula

$$\text{out} = \left\lfloor \frac{n + 2p - k}{s} \right\rfloor + 1$$

```python
def out(n, k=3, p=0, s=1):
    return (n + 2 * p - k) // s + 1

size, channels = 224, 3
for name, k, p, s, c in (("conv 7×7, stride 2", 7, 3, 2, 64), ("max pool 3×3, stride 2", 3, 1, 2, 64),
                         ("conv 3×3, same padding", 3, 1, 1, 128), ("conv 3×3, stride 2", 3, 1, 2, 256)):
    size, channels = out(size, k, p, s), c
    print(f"{name:24} → {size}×{size}×{channels}")
```

```output
conv 7×7, stride 2       → 112×112×64
max pool 3×3, stride 2   → 56×56×64
conv 3×3, same padding   → 56×56×128
conv 3×3, stride 2       → 28×28×256
```

```bench
id: pad-stride-pool
title: Padding, stride and pooling
fallback: Change the settings and see the output size and values.
```

## Why pad

Without padding the image shrinks at every layer and edge pixels are used less. **Same** padding, p = (k − 1)/2 with stride 1, keeps the size.

## Reading the formula

For the first line: (224 + 2×3 − 7)/2, rounded down, plus 1 is 112. Stride 2 halves height and width, and "same" padding with a 3×3 filter keeps them. As the maps shrink, the channel count is usually raised, keeping the cost per layer roughly balanced.

## Pooling

```python
import numpy as np
x = np.array([[1, 3, 2, 0], [4, 8, 1, 1], [0, 2, 9, 5], [1, 1, 3, 7]])
blocks = x.reshape(2, 2, 2, 2).swapaxes(1, 2)
print("max:    ", blocks.max(axis=(2, 3)).tolist())
print("average:", blocks.mean(axis=(2, 3)).tolist())
```

```output
max:     [[8, 2], [2, 9]]
average: [[4.0, 1.0], [1.0, 6.0]]
```

Max pooling keeps "was it here at all?" and tolerates small shifts. It has no weights. Many modern networks downsample with strided convolutions instead, and end with **global average pooling**: one number per channel, which accepts any input size.

## How much shift does pooling forgive?

```python
def pool(row):
    return [int(max(row[i:i + 2])) for i in range(0, len(row), 2)]

for shift_by in (0, 1, 2):
    row = np.zeros(8, dtype=int)
    row[2 + shift_by] = 9                                   # one bright spot
    print(f"spot at {2 + shift_by}: pooled {pool(row)}")
```

```output
spot at 2: pooled [0, 9, 0, 0]
spot at 3: pooled [0, 9, 0, 0]
spot at 4: pooled [0, 0, 9, 0]
```

Moving the spot from 2 to 3 changes nothing, since both fall in the same pair. Moving it on to 4 changes the output. So pooling tolerates small shifts **only within a window**, and a one-pixel move across a boundary can change the result. Stacked layers add some tolerance, but a CNN is not fully insensitive to position, which is why training images are usually shifted at random ([[Data Augmentation]]).

## Practise

<details><summary>n = 32, k = 5, p = 0, s = 1: output?</summary>
28.
</details>

## Key terms

* **Stride:** the step between filter positions.
