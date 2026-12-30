A **convolution** slides a small grid of weights, the **filter** or kernel, over an image and takes a weighted sum at every position. The same weights are used everywhere.

**You need:** [[From Linear Models to Neural Networks]] and [[Matrix Multiplication]].

![A 3×3 filter sits over part of an image and produces one number of the output.](_figures/conv.svg)

## Sliding a pattern

Think of the filter as a tiny template held over one patch. It multiplies, adds, and reports how well the patch matches. Then it moves one pixel and does the same, and the reports form a new image.

## From scratch

```python
import numpy as np

def conv2d(image, kernel):
    h, w = kernel.shape
    return np.array([[np.sum(image[r:r + h, c:c + w] * kernel)
                      for c in range(image.shape[1] - w + 1)]
                     for r in range(image.shape[0] - h + 1)])

image = np.zeros((5, 6), dtype=int)
image[:, 3:] = 1                                     # dark left, bright right
edge = np.array([[-1, 0, 1]] * 3)
print(image)
print(conv2d(image, edge))
```

```output
[[0 0 0 1 1 1]
 [0 0 0 1 1 1]
 [0 0 0 1 1 1]
 [0 0 0 1 1 1]
 [0 0 0 1 1 1]]
[[0 3 3 0]
 [0 3 3 0]
 [0 3 3 0]]
```

The output is large where brightness changes from left to right and zero on flat areas: an **edge detector**.

```bench
id: conv-slide
title: Slide a filter
fallback: Move a filter across an image and watch each output value being computed.
```

## Reading the output

The input has dark columns then bright ones. The filter gives 3 where its window straddles the boundary and 0 where the window sees one flat colour. The nine numbers of the filter are the same everywhere, so an edge is found wherever it lies.

## One output number, worked

```python
window = image[0:3, 1:4]                            # the patch under the filter, one step in
print("patch:")
print(window)
print("patch x filter:")
print(window * edge)
print("sum:", np.sum(window * edge))
```

```output
patch:
[[0 0 1]
 [0 0 1]
 [0 0 1]]
patch x filter:
[[0 0 1]
 [0 0 1]
 [0 0 1]]
sum: 3
```

Nine multiplications and a sum give one number. The left column of the patch is multiplied by −1, the right by +1, so the result is "right side minus left side".

## What one filter cannot see

```python
across = image.T                                     # the same edge, now horizontal
print("horizontal edge, vertical-edge filter:  ", conv2d(across, edge).ravel().tolist())
print("horizontal edge, horizontal-edge filter:", conv2d(across, edge.T).ravel().tolist())
```

```output
horizontal edge, vertical-edge filter:   [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
horizontal edge, horizontal-edge filter: [0, 0, 0, 3, 3, 3, 3, 3, 3, 0, 0, 0]
```

Turned on its side, the same edge is invisible to this filter. Weight sharing gives position for free, but not rotation or size: a network needs a different filter for each orientation, and learns them, many per layer ([[Filters, Feature Maps and Channels]]).

## Why not a dense layer

```python
pixels = 224 * 224 * 3
print(f"dense layer to 100 units: {pixels * 100 + 100:,} weights")
print(f"100 filters of 3×3×3:     {100 * (3 * 3 * 3) + 100:,} weights")
```

```output
dense layer to 100 units: 15,052,900 weights
100 filters of 3×3×3:     2,800 weights
```

Two assumptions make this possible: nearby pixels matter together (**locality**), and a pattern means the same wherever it is (**weight sharing**). Shift the input and the output shifts with it (**translation equivariance**).

## A naming note

Mathematical convolution flips the kernel first. Deep-learning libraries do not, so strictly they compute cross-correlation. Since the weights are learned, it makes no difference.

## Practise

<details><summary>What does the filter give on a perfectly flat area?</summary>
Zero, since its weights sum to zero.
</details>

## Key terms

* **Filter:** a small grid of shared weights.
* **Equivariance:** shifting the input shifts the output.
