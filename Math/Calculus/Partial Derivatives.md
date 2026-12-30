A function of several variables has a slope for each: change one, hold the rest, and differentiate. That is a **partial derivative**. A model with a million weights has a million of them.

**You need:** [[Derivatives]] and [[Derivative Rules]].

## Treat the others as constants

For f(x, y) = x²y + 3y:

∂f/∂x = 2xy  and  ∂f/∂y = x² + 3

The curly ∂ reminds you that other variables are being held still.

## One knob at a time

A mixing desk has many sliders. To learn what one does, move it a little and leave the others alone. The change in loudness per unit of movement is that slider's partial derivative, at the current settings.

## Slices

![A contour map of a bowl with a horizontal and a vertical line through one point, along which the two partial derivatives are measured.](_figures/slices.svg)

Cutting a surface along the x direction gives an ordinary curve, and its slope is ∂f/∂x.

```python
def f(x, y): return x * x * y + 3 * y

x, y, h = 2.0, 5.0, 1e-6
print(round((f(x + h, y) - f(x - h, y)) / (2 * h), 4), 2 * x * y)
print(round((f(x, y + h) - f(x, y - h)) / (2 * h), 4), x * x + 3)
```

```output
20.0 20.0
7.0 7.0
```

## Many small changes add up

Δf ≈ (∂f/∂x)Δx + (∂f/∂y)Δy

This is a dot product between the partial derivatives and the step, and it leads straight to the [[Gradients|gradient]].

## A model's partials

For one data point with error (wx + b − y)²:

```python
w, b, x, y = 2.0, 1.0, 3.0, 10.0
error = w * x + b - y
print("error", error, " d/dw", 2 * error * x, " d/db", 2 * error)
```

```output
error -3.0  d/dw -18.0  d/db -6.0
```

The weight's partial is scaled by its input. An input of zero teaches its weight nothing.

## Second partials

Differentiating twice can mix variables. For smooth functions the order does not matter: ∂²f/∂x∂y = ∂²f/∂y∂x. Here both are 2x.

## Practise

<details><summary>Find both partials of xy + y².</summary>
y and x + 2y.
</details>

## Key terms

* **Partial derivative:** the slope along one variable with the others fixed.
