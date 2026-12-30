Keep walking round the circle and your height rises and falls for ever. That is a **wave**: a pattern that repeats after a fixed **period**. Days, seasons, sound and the position codes in some neural networks are all described this way.

**You need:** [[Sine, Cosine and the Unit Circle]] and [[Graphs and Transformations]].

## Four numbers

y = A sin(2πx/T + φ) + c

| Number | Name | Effect |
| --- | --- | --- |
| A | amplitude | how high the swings are |
| T | period | how long before it repeats |
| φ | phase | where in the cycle it starts |
| c | offset | the middle level |

![A slow sine wave with a long period and a fast one with a quarter of that period, plotted together.](_figures/waves.svg)

**Frequency** is 1/T, the number of cycles per unit.

```python
from math import sin, pi

def wave(x, amplitude=1, period=1, phase=0, offset=0):
    return amplitude * sin(2 * pi * x / period + phase) + offset

# a temperature that repeats daily: mean 20, swing 6, warmest at 15:00
for hour in (3, 9, 15, 21, 27):
    print(f"{hour % 24:2}:00  {wave(hour, amplitude=6, period=24, phase=-3 * pi / 4, offset=20):.1f}")
```

```output
 3:00  14.0
 9:00  20.0
15:00  26.0
21:00  20.0
 3:00  14.0
```

## Time as a circle

Feed a model the hour as a number and 23 and 0 look far apart. Put the hour on a circle, as (sin, cos), and they are neighbours.

```python
from math import cos, dist

def on_circle(hour):
    return (sin(2 * pi * hour / 24), cos(2 * pi * hour / 24))

print("as numbers: ", abs(23 - 0), abs(12 - 0))
print("on a circle:", round(dist(on_circle(23), on_circle(0)), 2), round(dist(on_circle(12), on_circle(0)), 2))
```

```output
as numbers:  23 12
on a circle: 0.26 2.0
```

Both sine and cosine are needed: a sine alone gives the same value to 2:00 and 10:00.

## Reading the temperatures

The values swing 6 degrees either side of 20, peak at 15:00 and repeat after 24 hours, so 3:00 gives 14 again. Amplitude, offset, phase and period are all visible in five readings.

## Waves as building blocks

Adding waves of different periods makes complicated shapes, and many signals can be taken apart into waves again (**Fourier analysis**). Audio models often work on such a breakdown.

## Practise

<details><summary>What is the period of sin(3x)?</summary>
2π/3.
</details>

<details><summary>How would you encode the day of the week for a model?</summary>
As (sin 2πd/7, cos 2πd/7), so day 6 sits next to day 0.
</details>

## Key terms

* **Period:** the length of one full cycle.
* **Amplitude:** the height of a swing from the middle.
* **Phase:** the shift of the cycle's starting point.
