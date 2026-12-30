An **angle** measures a turn. **Degrees** cut a full turn into 360 parts. **Radians** measure it by the length of arc it sweeps on a circle of radius 1, so a full turn is 2π. Code and calculus use radians.

**You need:** [[Coordinates and Distance]].

## One radian

![A circle with an arc whose length equals the radius; the angle it spans is one radian, about 57.3 degrees.](_figures/radian.svg)

Lay the radius along the edge of the circle. The angle it spans is one radian. The whole edge is 2πr long, so 2π ≈ 6.283 radii fit round it.

| Degrees | 0 | 30 | 45 | 60 | 90 | 180 | 360 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Radians | 0 | π/6 | π/4 | π/3 | π/2 | π | 2π |

Multiply degrees by π/180 to get radians.

## The wheel picture

Roll a wheel of radius 1 along the ground. The distance travelled equals the angle turned, in radians. Degrees are a human choice of 360; radians are read off the circle itself.

## Why radians

The formulas come out clean: arc length is s = rθ and the slice's area is r²θ/2. Later, the slope of sin x is exactly cos x only when x is in radians.

## In code

```python
from math import radians, degrees, sin, pi
print(round(radians(60), 4), round(degrees(1), 2))
print(round(sin(90), 4), round(sin(radians(90)), 4))
```

```output
1.0472 57.3
0.894 1.0
```

The second line is a classic bug: `sin(90)` means 90 **radians**, about fourteen turns and a bit.

## Wrapping round

Turning 370° ends where 10° does. So the difference between two headings needs care: from 350° to 10° is 20°, not 340°.

```python
def turn(a, b):
    return (b - a + 180) % 360 - 180

print(turn(350, 10), turn(10, 350))
```

```output
20 -20
```

## Practise

<details><summary>How long is the arc of angle π/3 on a circle of radius 2?</summary>
2π/3 ≈ 2.09.
</details>

<details><summary>What is 3π/4 in degrees?</summary>
135.
</details>

## Key terms

* **Radian:** the angle whose arc equals the radius.
* **Arc:** a piece of a circle's edge.
