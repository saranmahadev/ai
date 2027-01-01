Subtracting one row from a whole table should be impossible: the shapes differ. NumPy does it anyway, by **stretching** the smaller one. This is called broadcasting. It makes code short, and it can turn a mistake into a plausible wrong answer.

**You need:** [[NumPy Arrays]].

## Stretching

Three people, two measurements each. We want to subtract each column's average.

```python
import numpy as np
people = np.array([[150.0, 50], [160, 70], [200, 90]])        # height in cm, weight in kg
average = people.mean(axis=0)
print("shapes:", people.shape, average.shape)
print(people - average)
```

```output
shapes: (3, 2) (2,)
[[-20. -20.]
 [-10.   0.]
 [ 30.  20.]]
```

The average has one row and the table has three. NumPy acts as if the average were written out three times.

## The rule

Write the two shapes under each other, **lined up on the right**. In each place the sizes must be equal, or one of them must be 1 (or missing). A 1 is stretched to fit.

```python
def fits(a, b):
    try:
        return f"{a} with {b} → {np.broadcast_shapes(a, b)}"
    except ValueError:
        return f"{a} with {b} → does not fit"

for a, b in (((3, 2), (2,)), ((3, 2), (3,)), ((3, 2), (3, 1)), ((3, 1), (1, 4))):
    print(fits(a, b))
```

```output
(3, 2) with (2,) → (3, 2)
(3, 2) with (3,) → does not fit
(3, 2) with (3, 1) → (3, 2)
(3, 1) with (1, 4) → (3, 4)
```

The second fails, and it is the one people want most often: to subtract one number per **row**. Lined up on the right, 2 meets 3. The third line is the repair: make the row numbers a column of shape (3, 1).

```python
row_average = people.mean(axis=1, keepdims=True)              # keepdims leaves a 1 where the axis was
print(row_average.shape)
print(people - row_average)
```

```output
(3, 1)
[[ 50. -50.]
 [ 45. -45.]
 [ 55. -55.]]
```

`keepdims=True` is worth a habit. It keeps the number of dimensions the same, and then the stretching does what you mean.

## The silent mistake

Here is the accident that has cost many people a day. A model's predictions come out as a column, (3, 1), and the true values are a flat list, (3,).

```python
predicted = np.array([[1.0], [2.0], [3.0]])                   # shape (3, 1)
true = np.array([1.0, 2.0, 3.0])                              # shape (3,)
print("perfect predictions, and the error is", np.mean((predicted - true) ** 2).round(2))
print("because the difference has shape", (predicted - true).shape)
print("repaired:", np.mean((predicted[:, 0] - true) ** 2))
```

```output
perfect predictions, and the error is 1.33
because the difference has shape (3, 3)
repaired: 0.0
```

The predictions are perfect and the error is 1.33. By the rule, (3, 1) with (3,) gives (3, 3): **every** prediction was compared with **every** true value. No error, no warning, just a number that will not go down in training.

One line prevents it:

```python
predicted = predicted[:, 0]
assert predicted.shape == true.shape, (predicted.shape, true.shape)
print("shapes agree")
```

```output
shapes agree
```

Put such a line before every loss you write yourself.

## All pairs, on purpose

What went wrong there is useful when you want it. To get the distance from each of 4 points to each of 2 centres, stretch both:

```python
points = np.array([[0.0, 0], [1, 0], [4, 4], [5, 4]])
centres = np.array([[0.0, 0], [5, 5]])
gaps = points[:, None, :] - centres[None, :, :]               # shape (4, 2, 2): point, centre, coordinate
print(np.sqrt((gaps ** 2).sum(axis=2)).round(1))
```

```output
[[0.  7.1]
 [1.  6.4]
 [5.7 1.4]
 [6.4 1. ]]
```

`None` adds a dimension of size 1, ready to be stretched. With large arrays, think of memory: 100,000 points against 100,000 points makes ten billion gaps.

## Practise

<details><summary>Images of shape (100, 28, 28) should each be divided by their own maximum. What shape must the maximum have?</summary>
(100, 1, 1): use images.max(axis=(1, 2), keepdims=True).
</details>

<details><summary>What shape results from (5, 1) + (1, 7), and from (5, 1) + (5,)?</summary>
(5, 7), and (5, 5). The second is usually an accident.
</details>

## Key terms

* **Broadcasting:** stretching dimensions of size 1 so that two arrays can be combined.
* **keepdims:** keeping a reduced axis as size 1.
