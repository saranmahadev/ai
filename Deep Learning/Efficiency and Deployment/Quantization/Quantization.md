**Quantization** stores a network's numbers with fewer bits, typically as 8-bit or 4-bit integers instead of 16- or 32-bit floats. The model gets smaller and often faster, at the price of a small rounding error in every number.

**You need:** [[Floating Point]] and [[Model Pruning]].

## Why bother

A model with 8 billion parameters takes 16 GB at 16 bits each and 4 GB at 4 bits. The first needs a serious graphics card, the second fits on a laptop. It also runs faster, because producing each word means reading every weight from memory, and there is a quarter as much to read.

It works because networks are tolerant. Nobody chose a weight to be 0.3017 for a reason; training happened to stop there, and 0.30 does the same job.

## Rounding to a ruler

Imagine a ruler with 255 marks spread over the range of your values. Each number is recorded as its nearest mark. The distance between marks is called the **scale** s. Store the number of the mark, an integer, and multiply by s to get the value back:

$$q = \text{round}(x / s), \qquad x \approx q \cdot s$$

```python
import numpy as np
w = np.array([-0.80, -0.30, 0.00, 0.45, 1.00])
s = np.abs(w).max() / 127                        # symmetric int8
q = np.round(w / s).astype(int)
print("scale     ", round(float(s), 6))
print("stored    ", q)
print("recovered ", np.round(q * s, 4))
print("errors    ", np.round(np.abs(w - q * s), 4), " maximum possible", round(float(s / 2), 4))
```

```output
scale      0.007874
stored     [-102  -38    0   57  127]
recovered  [-0.8031 -0.2992  0.      0.4488  1.    ]
errors     [0.0031 0.0008 0.     0.0012 0.    ]  maximum possible 0.0039
```

A value inside the range is never more than half a mark away from a mark, so the error is at most s/2. That one fact explains most of what follows: **make the scale small, and quantization is harmless.** The scale is the range divided by the number of marks, so there are two ways to do it: more marks (more bits) or a tighter range.

```bench
id: quantize-weights
title: Choose the number of bits
fallback: Change the bit width and watch the rounding error of a set of weights.
```

## One idea at a time

1. [[Zero Points and Calibration]]: fitting the ruler to values that are not centred on zero, and to values you have not seen yet.
2. [[Outliers and Clipping]]: one huge value stretches the ruler for everyone.
3. [[How Few Bits Are Enough]]: measuring where a network breaks.

## When to do it

* **After training** (post-training quantization): convert a finished model in minutes. Start here.
* **During training** (quantization-aware training): the network practises with the rounding and learns to live with it. More work, and worth it at very low bit widths ([Jacob and others, 2017](https://arxiv.org/abs/1712.05877)).

Whichever you use, test on your own task afterwards. An average score can stay level while one kind of input gets worse.

## Practise

<details><summary>Can the rounding error of an in-range value equal half the scale?</summary>
Yes, when it lies exactly midway between two marks; it cannot exceed it.
</details>

<details><summary>Why does storing fewer bits also make a model faster?</summary>
Much of the time goes into moving weights from memory to the processor. Fewer bits means less to move.
</details>

## Key terms

* **Quantization:** storing numbers on a coarse grid that needs fewer bits.
* **Scale:** the step between neighbouring representable values.
