A picture is a grid of numbers. So is a table of measurements, and so are the weights of a network. **NumPy** handles whole grids at once, and nearly everything in this curriculum rests on it.

**You need:** [[Lists and Dictionaries]] and [[Writing Functions]].

## One operation, all the numbers

Install it once with `pip install numpy`. Everyone shortens its name to `np`.

```python
import numpy as np

celsius = np.array([12.0, 18.5, 31.0])
print(celsius * 9 / 5 + 32)                 # every element, no loop
print(celsius > 15)                         # a yes or no for each
print(celsius[celsius > 15])                # keep only where the answer is yes

plain = [12.0, 18.5]
print(plain * 2)                            # a list does something quite different
```

```output
[53.6 65.3 87.8]
[False  True  True]
[18.5 31. ]
[12.0, 18.5, 12.0, 18.5]
```

The last line is worth remembering. With a list, `* 2` means "twice as many items". With an array it is arithmetic. If a calculation gives you something twice as long, you have a list where you thought you had an array.

## Why not a loop?

```python
import time
numbers = np.random.default_rng(0).random(2_000_000)

start = time.perf_counter()
total = 0.0
for x in numbers:
    total += x * x
loop = time.perf_counter() - start

start = time.perf_counter()
total_fast = (numbers * numbers).sum()
whole = time.perf_counter() - start
print("same answer:", np.isclose(total, total_fast))
print("the array version was at least 5 times faster:", loop / whole > 5)
```

```output
same answer: True
the array version was at least 5 times faster: True
```

An array stores its numbers side by side and all of one type, and hands the work to code written in a faster language. In a loop, Python unpacks every number separately. So think in whole arrays: "subtract the average from the column", not "for each row, subtract".

## Shape is everything

```python
grid = np.arange(12).reshape(3, 4)          # 3 rows, 4 columns
print(grid)
print("shape", grid.shape)
print("row 0:", grid[0], "  column 1:", grid[:, 1], "  one cell:", grid[2, 3])
print("sum of each column:", grid.sum(axis=0))
print("sum of each row:   ", grid.sum(axis=1))
```

```output
[[ 0  1  2  3]
 [ 4  5  6  7]
 [ 8  9 10 11]]
shape (3, 4)
row 0: [0 1 2 3]   column 1: [1 5 9]   one cell: 11
sum of each column: [12 15 18 21]
sum of each row:    [ 6 22 38]
```

The **shape** is the first thing to check in any array: how many rows, how many columns. By custom each row is an example and each column a feature.

`axis` confuses everybody at first. It names the direction that **disappears**. `axis=0` adds down the rows, so the rows vanish and one number per column is left. Check by shape: (3, 4) summed over axis 0 gives (4,).

`grid[:, 1]` reads "all rows, column 1".

## Views: the two-labels problem again

```python
row = grid[0]                               # not a copy: a window onto the same numbers
row[0] = 99
print(grid[0])
safe = grid[1].copy()
safe[0] = -1
print(grid[1])
```

```output
[99  1  2  3]
[4 5 6 7]
```

A slice of an array is a window onto the original, which saves memory and can change your data behind your back. Use `.copy()` when you want to alter a piece on its own.

## One type for all

An array holds one type. `np.array([1, 2, 3])` holds whole numbers, and putting 2.7 into it stores **2**, silently. If you will calculate with fractions, start with fractions: `np.array([1.0, 2.0, 3.0])`, or pass `dtype=float`.

## Practise

<details><summary>An array has shape (1000, 20). What is the shape of its mean over axis 0, and what does it mean?</summary>
(20,): the average of each of the 20 features over all 1,000 examples.
</details>

<details><summary>How do you select the rows of X where the label array y equals 1?</summary>
X[y == 1]. The comparison gives a yes or no for each row, and indexing keeps the rows with yes.
</details>

## Key terms

* **Array:** a grid of numbers of one type, with a shape.
* **Axis:** a direction in an array; an operation over an axis removes it.
* **View:** a window onto another array's numbers, not a copy.
