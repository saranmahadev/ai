The **gradient** ∇f is the vector of all partial derivatives. It points in the direction in which f rises fastest, and its length is that rate. Training moves the opposite way.

**You need:** [[Partial Derivatives]], [[Scalars and Vectors]] and [[Norms and Distance]].

## Why it is the steepest direction

Take a small step of length s in the unit direction u. The change is about s (∇f · u), and ∇f · u = ‖∇f‖ cos θ. That is largest when u points along ∇f, zero at right angles, and most negative directly opposite.

So the gradient is also **perpendicular to the contour lines**, along which f does not change.

## Downhill in fog

You want to get down a mountain and can see only your feet. Feel which direction rises fastest, then step the opposite way. The gradient is that direction, computed rather than felt.

## Follow it

```bench
id: contour-gradient
title: Follow the gradient on a contour map
fallback: Move a point on a contour map and see the gradient arrow, its length and the direction of steepest descent.
```

**Try this**

1. Compare the arrow's direction with the contour line under it.
2. Find where the arrow has length zero.
3. Find where the slope is steepest.

## Descending

```python
import numpy as np
f = lambda p: (p[0] - 1) ** 2 + 4 * (p[1] + 2) ** 2
grad = lambda p: np.array([2 * (p[0] - 1), 8 * (p[1] + 2)])

p = np.array([4.0, 1.0])
for step in range(41):
    if step % 10 == 0:
        print(f"step {step:2}  point {np.round(p, 4)}  value {f(p):.6f}")
    p = p - 0.1 * grad(p)
```

```output
step  0  point [4. 1.]  value 45.000000
step 10  point [ 1.3221 -2.    ]  value 0.103763
step 20  point [ 1.0346 -2.    ]  value 0.001196
step 30  point [ 1.0037 -2.    ]  value 0.000014
step 40  point [ 1.0004 -2.    ]  value 0.000000
```

## Checking a gradient

```python
def numerical(f, p, h=1e-6):
    return np.array([(f(p + h * e) - f(p - h * e)) / (2 * h) for e in np.eye(len(p))])

point = np.array([3.0, 0.0])
print(grad(point), np.round(numerical(f, point), 5))
```

```output
[ 4. 16.] [ 4. 16.]
```

This needs two evaluations per variable, fine for testing and hopeless for training a large model. [[Automatic Differentiation]] gets the whole gradient for about the price of a few evaluations.

## Practise

<details><summary>What is the gradient of x² + y² at (3, 4), and how long is it?</summary>
(6, 8), of length 10.
</details>

## Key terms

* **Gradient:** the vector of partial derivatives.
* **Contour:** a curve of constant value.
