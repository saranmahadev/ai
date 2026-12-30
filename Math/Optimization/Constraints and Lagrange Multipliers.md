Often the best value must satisfy a condition. **Lagrange multipliers** turn that into solving equations.

**You need:** [[Gradients]], [[Lines, Planes and Circles]] and [[Equations and Solving]].

## The picture

![Contour lines of a function and a straight constraint; at the best point the contour just touches the line and the two gradients are parallel.](_figures/tangency.svg)

While the constraint crosses contour lines, you can slide along it and improve. At the best point it only **touches** a contour, so the gradients are parallel:

$$\nabla f = \lambda \nabla g, \qquad g(x) = 0$$

```bench
id: constrained-contour
title: The best point on a line
fallback: Slide a point along a constraint and watch the value and the two gradient directions.
```

## Solve one

Maximise xy with x + y = 10. Then (y, x) = λ(1, 1), so x = y = 5.

```python
x = [i / 1000 for i in range(10001)]
best = max(x, key=lambda a: a * (10 - a))
print(best, best * (10 - best))
```

```output
5.0 25.0
```

## The fence picture

You want the highest point you can reach while staying on a fence line. Walk along it until you can climb no further: there the fence runs level with the slope, so the two gradients line up.

## What λ means

It is how fast the best value changes as the constraint is relaxed: a **price**. Here the best is (c/2)², with slope c/2 = 5 at c = 10.

```python
value = lambda c: (c / 2) ** 2
print(value(10.001) - value(10), "per", 0.001)
```

```output
0.005000249999998374 per 0.001
```

## Inequalities

For g(x) ≤ 0 either the constraint is not reached (λ = 0) or it is tight (λ ≥ 0). These are the **KKT conditions**. In a support vector machine only the points with λ > 0 matter.

## Where softmax comes from

Among all distributions over options with a given average score, the one of greatest entropy is p ∝ exp(βs). β is the multiplier of the score constraint.

```python
import numpy as np
s = np.array([1.0, 2.0, 3.0])
p = np.exp(s) / np.exp(s).sum()
H = lambda q: float(-(q * np.log(q)).sum())
direction = np.array([1.0, -2.0, 1.0]) * 0.02      # keeps the total and the average score
print(round(float(p @ s), 4), round(float((p + direction) @ s), 4))
print(round(H(p), 4), round(H(p + direction), 4), round(H(p - direction), 4))
```

```output
2.5752 2.5752
0.8324 0.8266 0.8266
```

Any move that keeps both constraints lowers the entropy.

## Practise

<details><summary>Minimise x² + y² with x + y = 2.</summary>
(1, 1), with value 2.
</details>

## Key terms

* **Lagrange multiplier:** the price of a constraint.
* **KKT conditions:** the rules for optima with inequality constraints.
