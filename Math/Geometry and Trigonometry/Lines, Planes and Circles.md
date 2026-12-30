Lines, planes and circles are the sets of points that satisfy a simple equation. The same equations draw the decision boundaries of classifiers, so it pays to see what each number in them does.

**You need:** [[Linear Functions]] and [[Coordinates and Distance]].

## A line as a test

Write a line as w₁x + w₂y + b = 0. Put any point into the left side. Zero means **on** the line; positive means one side, negative the other.

![A line, an arrow at right angles to it labelled w, a point on the positive side and a point on the negative side.](_figures/boundary.svg)

The numbers (w₁, w₂) are an arrow at right angles to the line, pointing to the positive side. It is called the **normal**. Changing b slides the line without turning it.

The distance from a point to the line is |w₁x + w₂y + b| divided by √(w₁² + w₂²).

```python
def side_and_distance(point, w, b):
    score = sum(wi * xi for wi, xi in zip(w, point)) + b
    return score, abs(score) / sum(wi * wi for wi in w) ** 0.5

w, b = (3, 4), -10
for point in [(0, 0), (2, 1), (4, 3)]:
    score, distance = side_and_distance(point, w, b)
    print(point, f"score {score:4}  distance {distance:.1f}")
```

```output
(0, 0) score  -10  distance 2.0
(2, 1) score    0  distance 0.0
(4, 3) score   14  distance 2.8
```

That is a **linear classifier**: the sign of the score picks the class, and the distance says how far from the boundary the point is.

## Why the sign tells the side

The score w·x + b changes steadily as you move in the direction of w. It is zero on the line, so going one way makes it positive and the other negative. Moving along the line leaves it unchanged.

## Planes and hyperplanes

With three coordinates, w·x + b = 0 is a flat plane. With n it is called a **hyperplane**, and the code above works unchanged. A [[Functions AI Loves|sigmoid]] applied to the score turns it into a probability.

Scaling w and b by the same positive number leaves the boundary where it is, yet makes every score larger. So a raw score is not a distance until divided by the length of w.

## Circles and spheres

All points at distance r from a centre (h, k):

(x − h)² + (y − k)² = r²

Less than r² is inside, more is outside. A circle is a boundary no single line can make, though a line can after adding a feature: with z = x² + y², the circle becomes z = r², which is flat in z. Choosing better features to straighten a boundary is a recurring idea.

## Practise

<details><summary>Is (0, 0) inside the circle with centre (1, 2) and radius 5?</summary>
Yes: 1 + 4 = 5, which is less than 25.
</details>

<details><summary>What is the distance from the origin to 3x + 4y − 10 = 0?</summary>
10/5 = 2.
</details>

## Key terms

* **Normal:** a direction at right angles to a line or plane.
* **Hyperplane:** the flat boundary w·x + b = 0 in any number of dimensions.
