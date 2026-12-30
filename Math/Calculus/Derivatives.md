The **derivative** is the instantaneous rate of change of a function: the slope of its curve at a point. It says which way is uphill and how steeply, which is exactly what a model needs in order to improve.

**You need:** [[Rate of Change]], [[Limits]] and [[Functions]].

## Slope of a hillside

Standing on a hill, you can feel which way is up and how steep it is underfoot, without seeing the whole landscape. The derivative is that local feeling, expressed as a number.

## The definition

f′(x) is the limit, as h → 0, of (f(x + h) − f(x))/h.

It is also written df/dx. For f(x) = x²: ((x + h)² − x²)/h = 2x + h, which approaches **2x**.

## Zoom until straight

Look closely enough at a smooth curve and it becomes a line. That line is the **tangent**, and the derivative is its slope:

f(x + h) ≈ f(x) + f′(x) h

This approximation is the most useful form of the idea: **a small change in the input times the derivative gives the change in the output**.

```python
f = lambda x: x ** 2
x, slope = 3, 6
for h in (0.5, 0.1, 0.01):
    print(f"h={h:4}  true {f(x + h):.4f}  tangent estimate {f(x) + slope * h:.4f}")
```

```output
h= 0.5  true 12.2500  tangent estimate 12.0000
h= 0.1  true 9.6100  tangent estimate 9.6000
h=0.01  true 9.0601  tangent estimate 9.0600
```

The error, h², shrinks far faster than h.

## Move the point

```bench
id: derivative-tangent
title: Slide the tangent along a curve
fallback: Move a point along a curve and watch the secant line become the tangent as the gap h shrinks, with the slope shown.
```

**Try this**

1. Find where the slope is zero.
2. Find where it is negative.
3. Shrink h and watch the secant settle.

## What the sign tells you

| f′(x) | The function is | To reduce it, move |
| --- | --- | --- |
| positive | rising | left |
| negative | falling | right |
| zero | flat | it may be a minimum, maximum or neither |

That table is **gradient descent** in one dimension: x ← x − η f′(x).

```python
x = 0.0
for step in range(1, 26):
    x -= 0.2 * 2 * (x - 3)          # derivative of (x - 3)^2
    if step % 5 == 0:
        print(step, round(x, 5))
```

```output
5 2.76672
10 2.98186
15 2.99859
20 2.99989
25 2.99999
```

## Estimating it numerically

The **central difference** looks both ways and is much more accurate than the one-sided version.

```python
from math import exp
h = 1e-5
forward = (exp(1 + h) - exp(1)) / h
central = (exp(1 + h) - exp(1 - h)) / (2 * h)
print(f"forward error {abs(forward - exp(1)):.1e}   central error {abs(central - exp(1)):.1e}")
```

```output
forward error 1.4e-05   central error 5.9e-11
```

This is how hand-written gradients are checked.

## Common pitfalls

* A derivative can fail to exist: at a corner or a jump.
* Zero slope does not mean minimum: x³ is flat at 0 and keeps rising.
* The derivative describes only the immediate neighbourhood. A large step may leave it far behind.

## Practise

<details><summary>Use the definition to differentiate 3x + 7.</summary>
(3(x + h) + 7 − 3x − 7)/h = 3.
</details>

## Key terms

* **Derivative:** the slope of a function at a point.
* **Tangent line:** the line that best matches a curve near a point.
* **Gradient descent:** stepping against the derivative.
