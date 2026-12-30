Each sublayer **adds** its result to what came in, instead of replacing it: x + f(x). That keeps a direct path through dozens of layers.

**You need:** [[Multi-Head Attention]] and [[Vanishing and Exploding Gradients]].

## Why add instead of replace

If each layer replaced its input, information from early layers would survive only if every later layer preserved it, which it would have to learn to do. With addition, keeping it is the default.

## The residual stream

Think of one running vector per position. Every sublayer reads it and writes a correction into it. A sublayer that has nothing to add can output nearly zero.

```python
import numpy as np
x = np.array([1.0, 2.0])
for name, f in (("adds", np.array([0.5, 0.0])), ("cancels", np.array([-0.8, -1.5]))):
    print(f"sublayer {name:8}: length {np.linalg.norm(x):.2f} → {np.linalg.norm(x + f):.2f}")
```

```output
sublayer adds    : length 2.24 → 2.50
sublayer cancels : length 2.24 → 0.54
```

A correction can lengthen the vector or shorten it: it is added, with its direction.

## The gradient

$$\frac{\partial (x + f(x))}{\partial x} = I + \frac{\partial f}{\partial x}$$

The identity term carries the error straight back, whatever f does.

## Why the identity matters for training

The gradient reaching an early layer is a product of one factor per layer above it. Without the I, those factors can all be small, and their product across dozens of layers vanishes. With it, there is always a term that passes through unchanged.

## What happens without it

[[Training a Transformer]] trains the same model with and without residual connections. At 2 layers both learn. At 12 layers, the version without them does not learn at all.

Source: He and others, [Deep residual learning](https://arxiv.org/abs/1512.03385) (2015).

## Practise

<details><summary>Why must the sublayer's output have the same width as its input?</summary>
The two are added element by element.
</details>

## Key terms

* **Residual stream:** the running vector that sublayers add to.
