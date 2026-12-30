A **tensor**, in machine learning, is a grid of numbers with any number of **axes**: a scalar has none, a vector one, a matrix two. Its **shape** lists the length of each axis. Getting shapes right is the daily work of writing models.

**You need:** [[Scalars and Vectors]] and [[Matrix Multiplication]].

## Common shapes

| Data | Typical shape |
| --- | --- |
| a batch of feature rows | (batch, features) |
| a batch of colour images | (batch, height, width, channels), or channels second |
| a batch of token embeddings | (batch, tokens, width) |

```python
import numpy as np
images = np.zeros((32, 224, 224, 3), dtype=np.float32)
print(images.ndim, images.size, f"{images.nbytes / 1e6:.1f} MB")
```

```output
4 4816896 19.3 MB
```

## Read a shape aloud

(32, 3, 224, 224) is "32 images, each with 3 colour planes of 224 by 224". Saying what each axis means catches most mistakes before the code runs.

## Rearranging

**Reshape** regroups the same numbers in the same order. **Transpose** changes the order of the axes. They are not the same.

```python
a = np.arange(6).reshape(2, 3)
print(a.tolist(), a.T.tolist(), a.reshape(3, 2).tolist())
print(images.reshape(32, -1).shape, images.transpose(0, 3, 1, 2).shape)
```

```output
[[0, 1, 2], [3, 4, 5]] [[0, 3], [1, 4], [2, 5]] [[0, 1], [2, 3], [4, 5]]
(32, 150528) (32, 3, 224, 224)
```

Using reshape where a transpose is meant gives the right shape and scrambled data, with no error.

## Reducing an axis

A sum or mean over an axis removes it.

```python
x = np.arange(12).reshape(3, 4)
print(x.sum(axis=0), x.sum(axis=1), x.sum(axis=1, keepdims=True).shape)
```

```output
[12 15 18 21] [ 6 22 38] (3, 1)
```

Read `axis=0` as "collapse the rows".

The rules for combining different shapes have their own lesson: [[Broadcasting and Einsum]].

## A word of caution

In physics, "tensor" means something stricter, an object with rules for how it changes under a change of coordinates. Here it means a multi-dimensional array.

## Practise

<details><summary>What shape results from multiplying (32, 150528) by (150528, 10)?</summary>
(32, 10).
</details>

## Key terms

* **Axis:** one dimension of an array.
* **Shape:** the list of axis lengths.
