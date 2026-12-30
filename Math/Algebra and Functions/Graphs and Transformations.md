A **graph** draws a function: input along the bottom, output up the side. Four moves, shifting up or sideways and stretching or flipping, turn one known shape into a whole family, all captured by a·f(x − h) + k.

**You need:** [[Functions]].

## Why sideways is backwards

The function only sees what is inside the brackets. In f(x − 3), the value that used to appear at x = 0 now needs x = 3 to produce the same input, so every feature appears 3 further right.

## The four moves

| Change | Effect |
| --- | --- |
| f(x) + k | up by k |
| f(x − h) | **right** by h |
| a·f(x) | stretched vertically by a; flipped if a < 0 |
| f(bx) | squeezed horizontally by b |

The sideways one feels backwards. f(x − 3) at x = 3 shows what f showed at 0, so the picture has moved 3 to the right.

![The parabola x squared and the transformed parabola two times x minus three squared plus one, whose lowest point is at 3, 1.](_figures/transform.svg)

## Try it

```bench
id: graph-transform
title: Shift, stretch, flip
fallback: A base curve with sliders for the stretch a, the horizontal shift h and the vertical shift k, showing a·f(x − h) + k.
```

**Try this**

1. Move h alone, and check which way a positive h goes.
2. Make a negative.
3. Switch the base curve and confirm the same three sliders behave the same way.

**What you should notice:** the moves do not depend on the shape. Learn them once.

## Why models care

A neuron computes f(wx + b). Changing w squeezes or flips the activation curve, and changing b slides it: the step happens at x = −b/w.

```python
from math import exp
sigmoid = lambda z: 1 / (1 + exp(-z))

for w, b in [(1, 0), (5, 0), (5, -10)]:
    print(f"w={w:2} b={b:3}:", [round(sigmoid(w * x + b), 2) for x in (0, 1, 2, 3, 4)])
```

```output
w= 1 b=  0: [0.5, 0.73, 0.88, 0.95, 0.98]
w= 5 b=  0: [0.5, 0.99, 1.0, 1.0, 1.0]
w= 5 b=-10: [0.0, 0.01, 0.5, 0.99, 1.0]
```

A larger w makes a sharper switch, and the bias moves where it switches. Standardising data, (x − μ)/σ, is also a shift followed by a stretch.

## Practise

<details><summary>Where is the lowest point of (x + 2)² − 5?</summary>
At (−2, −5): x + 2 = x − (−2), so the shift is to the left.
</details>

<details><summary>How does −f(x) differ from f(−x)?</summary>
−f(x) flips top to bottom; f(−x) flips left to right.
</details>

## Key terms

* **Translation:** sliding a graph without changing its shape.
* **Reflection:** flipping it in a line.
