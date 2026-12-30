A **polynomial** is a sum of powers of x with coefficients, such as 3x³ − 2x + 5. The simplest curved one, the **quadratic** ax² + bx + c, draws a parabola, and near its lowest point almost every smooth loss looks like one.

**You need:** [[Graphs and Transformations]], [[Linear Functions]] and [[Exponents and Roots]].

## Completing the square

Rewriting a quadratic shows everything about it:

x² − 6x + 5 = (x² − 6x + 9) − 4 = (x − 3)² − 4

So it is x² moved right 3 and down 4: lowest point (3, −4), crossing zero where (x − 3)² = 4, at x = 1 and 5.

Doing the same with letters gives the **quadratic formula**:

x = (−b ± √(b² − 4ac)) / 2a

The **discriminant** b² − 4ac counts the real roots: two if positive, one if zero, none if negative. The tip is at x = −b/2a.

```python
from math import sqrt

def roots(a, b, c):
    d = b * b - 4 * a * c
    if d < 0:
        return []
    return sorted({(-b - sqrt(d)) / (2 * a), (-b + sqrt(d)) / (2 * a)})

for coefficients in [(1, -5, 6), (1, -4, 4), (1, 0, 1)]:
    print(coefficients, "->", roots(*coefficients))
```

```output
(1, -5, 6) -> [2.0, 3.0]
(1, -4, 4) -> [2.0]
(1, 0, 1) -> []
```

## Try it

```bench
id: parabola-roots
title: Parabolas and their roots
fallback: Sliders for a, b and c draw a parabola and mark its tip, its roots and the discriminant.
```

**Try this**

1. Slide c until the two roots merge into one, then disappear.
2. Make a negative. What is the tip now?
3. Change b alone and watch the path the tip takes.

## Why parabolas are everywhere

Zoom in on the bottom of almost any smooth valley and it looks like a parabola. So what you learn about quadratics, where the lowest point is and how sharply it curves, applies approximately to losses far more complicated.

## Higher powers

A polynomial of degree n has at most n roots and n − 1 turns. More degrees bend more, which fits more points, including their noise. Through any n + 1 points with different x values there is exactly one polynomial of degree at most n, so a high enough degree fits the training data perfectly and can swing wildly between points.

## Squared loss is a parabola

For one weight and data (x, y), the total squared error is a quadratic in w, so its best value is at the tip:

```python
xs, ys = [1, 2, 3], [2.1, 3.9, 6.2]
a = sum(x * x for x in xs)
b = -2 * sum(x * y for x, y in zip(xs, ys))
print("best w:", round(-b / (2 * a), 4))
```

```output
best w: 2.0357
```

No search was needed. With many weights the bowl has many directions, and its curvature is described by the [[Hessian]].

## Practise

<details><summary>Factor x² − 5x + 6.</summary>
(x − 2)(x − 3).
</details>

<details><summary>Where is the lowest point of 2x² − 8x + 3?</summary>
x = 8/4 = 2, where the value is −5.
</details>

## Key terms

* **Degree:** the highest power.
* **Root:** an input giving zero.
* **Discriminant:** b² − 4ac.
