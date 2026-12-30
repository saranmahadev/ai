The **second derivative** is the derivative of the derivative: how fast the slope is changing. Positive means the curve cups upward, negative that it caps over. It tells minima from maxima and sets how big a step can safely be.

**You need:** [[Derivatives]] and [[Derivative Rules]].

## Position, velocity, acceleration

f gives where you are, f′ how fast, f″ how fast that is changing.

| f″ | Shape | A flat spot there is a |
| --- | --- | --- |
| positive | cup | minimum |
| negative | cap | maximum |
| zero | undecided | look further |

Where f″ changes sign is an **inflection point**.

## Convexity

A function with f″ ≥ 0 everywhere is **convex**: the line between any two points of its graph never goes below it. A convex function has no false minima, which is why convex problems such as least squares are reliable.

## Reading the four rates

With c = 10, the limit is 2/c = 0.2. At 0.1 each step lands exactly at the bottom. At 0.19 it overshoots but closes in, slowly. At 0.21 each overshoot is bigger than the last and x reaches 117.

## Curvature sets the step size

For f(x) = (c/2)x², a gradient step gives x ← x(1 − ηc).

```python
for rate in (0.05, 0.1, 0.19, 0.21):
    x, curvature = 1.0, 10
    for _ in range(50):
        x -= rate * curvature * x
    print(f"rate {rate:4}: x after 50 steps = {x:.3g}")
```

```output
rate 0.05: x after 50 steps = 8.88e-16
rate  0.1: x after 50 steps = 0
rate 0.19: x after 50 steps = 0.00515
rate 0.21: x after 50 steps = 117
```

Below 2/c it converges; above, it grows without limit. Sharp curvature forces small steps.

## Newton's method

Fit a parabola at the current point and jump to its bottom: x ← x − f′(x)/f″(x).

```python
from math import exp
x = 0.0                               # minimise e^x - 2x
for step in range(5):
    x -= (exp(x) - 2) / exp(x)
    print(step + 1, f"{x:.10f}")
```

```output
1 1.0000000000
2 0.7357588823
3 0.6940422999
4 0.6931475811
5 0.6931471806
```

The answer is ln 2 ≈ 0.6931471806, and the number of correct digits roughly doubles each time. With millions of variables, the second derivatives are too many to store, which is why training uses first derivatives.

## Practise

<details><summary>Is x⁴ at 0 a minimum, though f″(0) = 0?</summary>
Yes. The second-derivative test is silent, but x⁴ is positive on both sides.
</details>

## Key terms

* **Convex:** cupped upward everywhere.
* **Inflection point:** where curvature changes sign.
