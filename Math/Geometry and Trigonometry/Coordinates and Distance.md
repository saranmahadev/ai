**Coordinates** locate a point with numbers, and a **distance** says how far apart two points are. Once an object is described by numbers it is a point, and "similar" can mean "near". Much of machine learning starts from that move.

**You need:** [[Variables and Expressions]] and [[Exponents and Roots]].

## Points

Choose an origin and axes at right angles. The point (3, 4) is 3 along and 4 up. A third number gives a point in space, and nothing stops a list having 3,000 numbers, though it can no longer be drawn.

A house with 90 m², 3 rooms and 12 years of age is the point (90, 3, 12).

## Straight-line distance

![A right triangle from point 1, 2 to point 4, 6 with legs of 3 and 4 and a longest side of 5.](_figures/distance.svg)

The gaps along each axis are the short sides of a right triangle, and the distance is the long one. Pythagoras' theorem gives d² = 3² + 4², so d = 5. With more coordinates you simply keep adding squared gaps:

d = √((x₁ − y₁)² + (x₂ − y₂)² + … + (xₙ − yₙ)²)

## Why the formula still works in 3,000 dimensions

Each new coordinate adds one more right angle: the distance across the first axes is one short side, the new gap the other. Repeat for every axis and the squared gaps simply accumulate.

## Other ways to be far

| Name | Formula | Picture |
| --- | --- | --- |
| Euclidean | √ of the summed squares | as the crow flies |
| Manhattan | sum of the absolute gaps | walking city blocks |
| Chebyshev | largest absolute gap | a chess king's moves |

```python
def euclidean(a, b): return sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5
def manhattan(a, b): return sum(abs(x - y) for x, y in zip(a, b))
def chebyshev(a, b): return max(abs(x - y) for x, y in zip(a, b))

a, b = (1, 2), (4, 6)
print(euclidean(a, b), manhattan(a, b), chebyshev(a, b))
```

```output
5.0 7 4
```

## Reading the three distances

Between the same two points, the straight line is 5.0, the city-block route 7 and the largest single gap 4. Which is right depends on what moving costs in your problem.

## Units decide who is near

Which house is more like house A?

```python
a = (90, 3)        # size in square metres, rooms
b = (100, 3)       # a bit bigger, same rooms
c = (91, 8)        # nearly the same size, five more rooms
print("metres:        ", round(euclidean(a, b), 2), round(euclidean(a, c), 2))

def rescale(p): return (p[0] / 30, p[1] / 1.5)     # typical spread of each feature
print("in spreads:    ", round(euclidean(rescale(a), rescale(b)), 2), round(euclidean(rescale(a), rescale(c)), 2))
```

```output
metres:         10.0 5.1
in spreads:     0.33 3.33
```

In raw numbers C is closer, because size is measured on a bigger scale. After dividing by each feature's spread, B is. Distance-based methods need features scaled with care.

## Practise

<details><summary>How far is (2, −1) from (−1, 3)?</summary>
√(9 + 16) = 5.
</details>

<details><summary>What is the midpoint of (1, 2) and (4, 6)?</summary>
(2.5, 4), the average of each coordinate.
</details>

## Key terms

* **Coordinates:** the numbers that locate a point.
* **Euclidean distance:** straight-line distance.
* **Manhattan distance:** the sum of the gaps along each axis.
