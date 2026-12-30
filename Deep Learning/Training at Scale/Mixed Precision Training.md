Do the heavy arithmetic in **16 bits** and keep what is sensitive in 32. Memory halves and hardware runs faster, provided the two weaknesses of 16-bit numbers are handled.

**You need:** [[Why GPUs and Accelerators]] and [[Floating Point]].

## The weaknesses

```python
import numpy as np
with np.errstate(over="ignore"):
    print("largest float16:     ", np.finfo(np.float16).max)
    print("70000 becomes:       ", np.float16(70000))
    print("1e-8 becomes:        ", np.float16(1e-8))
    print("2048 + 1 equals:     ", np.float16(2048) + np.float16(1))
```

```output
largest float16:      6.55e+04
70000 becomes:        inf
1e-8 becomes:         0.0
2048 + 1 equals:      2.048e+03
```

A narrow range (overflow, **underflow** of tiny gradients) and few digits (small updates vanish when added to larger numbers).

**bfloat16** keeps float32's range with even fewer digits, so underflow is rarely a problem.

## Why fewer bits are usually enough

The forward pass and most gradients tolerate rounding, since training is noisy anyway. The trouble is at the extremes: very small gradients become zero, and very large values become infinite.

## Loss scaling

With float16, multiply the loss by a large factor before the backward pass, so gradients are scaled too, then divide before updating:

```python
grad, scale = 1e-8, 65536.0
print("direct:          ", np.float16(grad))
scaled = np.float16(grad * scale)
print("scaled, unscaled:", float(scaled) / scale)
```

```output
direct:           0.0
scaled, unscaled: 9.997165761888027e-09
```

```bench
id: loss-scale
title: Scale the loss
fallback: Change a gradient's size and the loss scale and see whether it survives 16 bits.
```

**Dynamic** scaling lowers the factor and skips the step when an overflow appears, and raises it again later.

## Reading the two lines

The gradient 1e-8 is too small for float16 and becomes exactly zero, so those weights would never move. Multiplying the loss first lifts it into the representable range, and dividing afterwards, in float32, gives 9.997e-09, close to the true value.

## In PyTorch

```python no-run
import torch
x = torch.randn(64, 512)
layer = torch.nn.Linear(512, 512)
with torch.autocast("cpu", dtype=torch.bfloat16):
    y = layer(x)
    loss = y.pow(2).mean()
print("output:", y.dtype, "| weights:", layer.weight.dtype)
loss.backward()
print("gradient:", layer.weight.grad.dtype)
```

```text
output: torch.bfloat16 | weights: torch.float32
gradient: torch.float32
```

`autocast` picks the precision per operation. Source: Micikevicius and others, [Mixed Precision Training](https://arxiv.org/abs/1710.03740) (2017).

## Practise

<details><summary>Why keep a 32-bit copy of the weights with float16?</summary>
Small updates would otherwise round away.
</details>

## Key terms

* **Loss scaling:** multiplying the loss to keep gradients representable.
