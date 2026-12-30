The **receptive field** of an output unit is the part of the input that can affect it. It grows with depth, and faster after downsampling.

**You need:** [[Padding, Stride and Pooling]] and [[Why Depth Helps]].

## The recurrence

Track the field r and the jump j (input pixels between neighbouring units):

$$r' = r + (k-1)\,j,\qquad j' = j\cdot s$$

```python
def receptive_field(layers):
    r, j, out = 1, 1, []
    for k, s in layers:
        r, j = r + (k - 1) * j, j * s
        out.append(r)
    return out

print("six 3×3 convolutions:     ", receptive_field([(3, 1)] * 6))
print("with 2×2 pools in between:", receptive_field([(3, 1), (3, 1), (2, 2)] * 3))
```

```output
six 3×3 convolutions:      [3, 5, 7, 9, 11, 13]
with 2×2 pools in between: [3, 5, 6, 10, 14, 16, 24, 32, 36]
```

## Dilation

A **dilated** filter leaves gaps between its weights, covering more without more parameters: k becomes d(k − 1) + 1.

```python
print(receptive_field([(2 * d + 1, 1) for d in (1, 2, 4, 8, 16)]))
```

```output
[3, 7, 15, 31, 63]
```

Exponential growth from doubling dilations, as used for audio ([WaveNet, 2016](https://arxiv.org/abs/1609.03499)) and segmentation.

## Theory and practice

The **effective** receptive field, the pixels that really influence the output, is much smaller than the theoretical one and concentrated at the centre ([Luo and others, 2017](https://arxiv.org/abs/1701.04128)). A network cannot use context it cannot see: recognising a large object needs a large enough field.

## Practise

<details><summary>Field of two 3×3 layers with stride 1?</summary>
5.
</details>

## Key terms

* **Dilation:** the spacing between a filter's weights.
