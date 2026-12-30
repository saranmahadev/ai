Walk round a circle of radius 1. Your horizontal position is the **cosine** of the angle you have turned and your height is its **sine**. These two functions describe rotation, direction and everything that repeats.

**You need:** [[Angles and Radians]] and [[Functions]].

## The definition

After turning θ from the right-hand axis you are at (cos θ, sin θ).

| θ | 0 | π/6 | π/4 | π/3 | π/2 | π |
| --- | --- | --- | --- | --- | --- | --- |
| cos θ | 1 | √3/2 | √2/2 | 1/2 | 0 | −1 |
| sin θ | 0 | 1/2 | √2/2 | √3/2 | 1 | 0 |

In a right triangle with longest side h, the side next to θ is h cos θ and the side facing it is h sin θ. **Tangent** is sin θ / cos θ, the slope of the line from the centre.

Because the point is on the circle, cos²θ + sin²θ = 1.

```bench
id: unit-circle
title: Trace the unit circle
fallback: A slider sets an angle; the bench shows the point on the unit circle with its cosine and sine, and draws the two waves as the angle grows.
```

**Try this**

1. Find every angle where the sine is 0.5.
2. Find where sine and cosine are equal.
3. Go past 180°. Which of the two changes sign first?

**What you should notice:** the cosine wave is the sine wave started a quarter turn early.

## The shadow of a turning point

Imagine a lamp above and a lamp to the side of a point going round the circle. One shadow moves along the floor (cosine), the other up the wall (sine). Both swing between −1 and 1.

## Going backwards

Given a point, what angle? Use `atan2(y, x)`, which looks at both signs. Dividing y by x alone cannot tell opposite directions apart.

```python
from math import atan2, atan, degrees
for x, y in [(1, 1), (-1, -1), (0, 2)]:
    print((x, y), "atan2:", round(degrees(atan2(y, x))), "| atan(y/x):", round(degrees(atan(y / x))) if x else "divide by zero")
```

```output
(1, 1) atan2: 45 | atan(y/x): 45
(-1, -1) atan2: -135 | atan(y/x): 45
(0, 2) atan2: 90 | atan(y/x): divide by zero
```

## Rotating a point

To turn (x, y) by θ about the origin:

(x cos θ − y sin θ,  x sin θ + y cos θ)

```python
from math import cos, sin, pi, hypot

def rotate(p, angle):
    x, y = p
    return (round(x * cos(angle) - y * sin(angle), 3), round(x * sin(angle) + y * cos(angle), 3))

p = (3, 4)
q = rotate(p, pi / 2)
print(q, hypot(*p), hypot(*q))
```

```output
(-4.0, 3.0) 5.0 5.0
```

Rotation changes direction and keeps length. It is your first example of a matrix at work; Linear Algebra writes it as one.

## Practise

<details><summary>A 10 m ramp rises at 30°. How high and how far along?</summary>
10 sin 30° = 5 m up, 10 cos 30° ≈ 8.66 m along.
</details>

## Key terms

* **Unit circle:** the circle of radius 1 about the origin.
* **atan2:** the angle of a point, using the signs of both coordinates.
