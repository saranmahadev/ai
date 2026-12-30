Vectors can be **added**, **subtracted** and **scaled**, each component by component. Averaging data, moving a point and updating a model's weights are all these three moves.

**You need:** [[Scalars and Vectors]].

## The three moves

| Operation | Example | Picture |
| --- | --- | --- |
| add | (1, 2) + (3, 1) = (4, 3) | walk one arrow, then the other |
| subtract | (4, 3) − (1, 2) = (3, 1) | from the tip of the second to the tip of the first |
| scale | 2 × (1, 2) = (2, 4) | stretch; a negative number also reverses |

![Arrows a and b placed end to end, and their sum drawn from the start to the finish.](_figures/vector-add.svg)

Order does not matter in addition, and scaling distributes: c(a + b) = ca + cb. Only vectors of the same dimension can be added.

## In code

```python
import numpy as np
a, b = np.array([1, 2]), np.array([3, 1])
print(a + b, a - b, 2 * a, a * b)
```

```output
[4 3] [-2  1] [2 4] [3 2]
```

The last result multiplies matching entries. It is the **element-wise** (Hadamard) product, not the dot product.

## Directions as differences

b − a is the step that takes you from a to b. Adding that step to a third vector applies the same change to it, which is the idea behind shifting a model's weights and behind word-vector analogies.

## Averages

The mean of several vectors is their sum divided by their count. It is the **centroid**, the middle of the cloud.

```python
houses = np.array([[90, 3, 12], [120, 4, 5], [60, 2, 30]])
centre = houses.mean(axis=0)
print(centre, "\n", houses - centre)
```

```output
[90.          3.         15.66666667]
 [[  0.           0.          -3.66666667]
 [ 30.           1.         -10.66666667]
 [-30.          -1.          14.33333333]]
```

Subtracting the mean from every row is **centring**, a first step in many methods.

## The learning step

new weights = old weights − step size × gradient

The gradient is a vector pointing the way the error grows fastest, so we step the other way.

```python
w, gradient = np.array([0.5, -1.0]), np.array([2.0, -4.0])
print(w - 0.1 * gradient)
```

```output
[ 0.3 -0.6]
```

## Practise

<details><summary>What vector takes you from (2, 5) to (1, 8)?</summary>
(−1, 3): destination minus start.
</details>

## Key terms

* **Element-wise:** done separately to each matching pair.
* **Centroid:** the average of a set of vectors.
