A bakery makes bread and cake. Each takes flour and time in the oven, and each earns something. How much of each should it bake? Problems like this, with a straight-line goal and straight-line limits, are so common that they have their own method. It always finds the best answer.

**You need:** [[Inequalities]], [[Lines, Planes and Circles]] and [[Constraints and Lagrange Multipliers]].

## Draw it

Say x loaves and y cakes.

* A loaf earns 2 and a cake 5: maximise **2x + 5y**.
* Flour: x + y ≤ 80
* Oven: x + 4y ≤ 200
* Neither can be negative.

Every limit cuts the plane in two and throws away one side. What is left is a region with straight edges and corners.

![A region with straight edges. Parallel dashed lines of equal profit sweep across it, and the last one touches it at a corner.](_figures/lp.svg)

All points that earn the same lie on a straight line. Push that line outwards as far as it will go. The last thing it touches is a **corner** (or sometimes a whole edge, with corners at both ends).

So you never have to look inside. The best answer is always at a corner.

```python
from itertools import combinations
import numpy as np
A = np.array([[1, 1], [1, 4], [-1, 0], [0, -1]], float)      # each row: A·(x, y) ≤ b
b = np.array([80, 200, 0, 0], float)
earn = np.array([2, 5.0])

for i, j in combinations(range(4), 2):
    M = A[[i, j]]
    if abs(np.linalg.det(M)) < 1e-9:
        continue
    p = np.linalg.solve(M, b[[i, j]]) + 0.0                  # where two limits cross
    allowed = (A @ p <= b + 1e-9).all()
    print(f"corner {p.round(1)}  {'earns ' + format(earn @ p, '.0f') if allowed else 'not allowed'}")
```

```output
corner [40. 40.]  earns 280
corner [ 0. 80.]  not allowed
corner [80.  0.]  earns 160
corner [ 0. 50.]  earns 250
corner [200.   0.]  not allowed
corner [0. 0.]  earns 0
```

40 loaves and 40 cakes. Not only cakes, though each earns more than twice as much: they hog the oven.

## Too many corners

With 2 products and 4 limits, you can check every corner. With 50 products and 100 limits there are more corners than you could ever visit.

The **simplex method** (George Dantzig, 1947) walks. From a corner, it goes along an edge to a neighbour that earns more, and stops when no neighbour does. The region has no dents, so there are no false summits: the corner where it stops is the best one.

In practice it visits only a handful of corners. Solvers today handle problems with millions of unknowns.

## What is an extra hour worth?

At the best point, both flour and oven are used up. What would one more unit of oven time bring?

```python
def best(flour, oven):
    M = np.array([[1, 1], [1, 4.0]])
    return earn @ np.linalg.solve(M, [flour, oven])
print("one more unit of oven: ", round(best(80, 201) - best(80, 200), 2))
print("one more unit of flour:", round(best(81, 200) - best(80, 200), 2))
```

```output
one more unit of oven:  1.0
one more unit of flour: 1.0
```

These are the **shadow prices**, and they are often worth more than the plan itself. If someone rents you an oven for less than 1 per unit, take it. For a limit that isn't used up, the price is 0. They are the [[Constraints and Lagrange Multipliers|multipliers]] you know, and [[Duality]] shows where they come from.

## Seeing straight lines where there are none

Some problems don't look straight, and become so with a trick. To minimise |e|, which has a kink, bring in a new unknown t, and demand t ≥ e and t ≥ −e. Now minimise t. Fitting a line by the smallest **absolute** errors becomes a linear program in this way, and so does "make the worst case as good as possible".

## Whole numbers change everything

Half a loaf is fine. Half a bus isn't. If the unknowns must be **whole**, rounding can fail: the rounded point may break a limit, or be far from the best. This is **integer programming**, and it can be as hard as the hardest puzzles. Solvers solve the version with fractions first. That gives a bound which no whole-number solution can beat, and then they split into cases.

## Where it is used

Planning of routes, shifts, factories and power grids; mixing animal feed; and inside other methods, such as transport ([[Optimal Transport]]).

It isn't how neural networks are trained. Their losses are curved and full of valleys.

## Practise

<details><summary>Cakes now earn 9. Where is the best corner?</summary>
40 and 40 earns 440. Only cakes, 50 of them, earns 450. The best corner has moved.
</details>

<details><summary>What does it mean if the region is empty?</summary>
The limits contradict each other, and there is no plan at all. A solver will tell you so, and that is useful news.
</details>

## Key terms

* **Linear program:** maximising or minimising a straight-line goal within straight-line limits.
* **Simplex method:** walking from corner to better corner.
* **Shadow price:** how much the best result improves if a limit is loosened by one unit.
