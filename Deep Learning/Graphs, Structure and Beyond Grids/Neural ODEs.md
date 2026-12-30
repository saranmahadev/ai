A residual network computes h + f(h), layer after layer. Read that as small time steps and the limit is a **differential equation** whose right-hand side is a network.

**You need:** [[Residual and Skip Connections]] and [[Rate of Change]].

## From layers to time

A residual network nudges its state a little at every layer. Make the nudges smaller and more numerous and the layers become moments in a continuous flow.

## The idea

$$\frac{dh}{dt} = f_\theta(h, t)$$

The input is the state at time 0 and the output the state at time 1. A numerical **solver** replaces the fixed stack of layers ([Chen and others, 2018](https://arxiv.org/abs/1806.07366)).

## Steps as layers

Euler's method is exactly a residual network with shared f: h ← h + Δt·f(h). On dh/dt = h the exact answer at time 1 is e:

```python
import math
for steps in (1, 4, 16, 64, 256):
    h = 1.0
    for _ in range(steps):
        h += h / steps
    print(f"{steps:3} steps: {h:.4f}   error {math.e - h:.4f}")
```

```output
  1 steps: 2.0000   error 0.7183
  4 steps: 2.4414   error 0.2769
 16 steps: 2.6379   error 0.0804
 64 steps: 2.6973   error 0.0209
256 steps: 2.7130   error 0.0053
```

```bench
id: euler-steps
title: Choose the step size
fallback: Change the number of solver steps and compare the path with the exact curve.
```

Accuracy is bought with computation, and can be chosen **after** training.

## Reading the error column

Each time the number of steps is quadrupled the error falls about fourfold (0.277, 0.080, 0.021, 0.005), which is what a first-order method does. In the stiff case 10 steps give 1.0e+06 where the truth is nearly zero: not a small error but a complete failure.

## When solvers struggle

If some part of the system changes very fast (**stiff**), explicit steps that are too large explode:

```python
for steps in (10, 40, 100):
    h = 1.0
    for _ in range(steps):
        h += (-50 * h) / steps
    print(f"dh/dt = -50h with {steps:3} steps: h(1) = {h:.1e}   (true {math.exp(-50):.1e})")
```

```output
dh/dt = -50h with  10 steps: h(1) = 1.0e+06   (true 1.9e-22)
dh/dt = -50h with  40 steps: h(1) = 8.3e-25   (true 1.9e-22)
dh/dt = -50h with 100 steps: h(1) = 7.9e-31   (true 1.9e-22)
```

## What is special

* **Memory:** gradients can be computed by solving a second equation backwards (the **adjoint method**), without storing every step, at some cost in accuracy.
* **Irregular time series:** the state can be evaluated at any time.
* **Limit:** trajectories of an ODE never cross, so some mappings (in one dimension, x → −x) are impossible without extra dimensions ([Dupont and others, 2019](https://arxiv.org/abs/1904.01681)).

Solving is often slow, so plain Neural ODEs are rare in mainstream models. The viewpoint matters: [[Flow Matching]] and diffusion sampling solve equations of this kind.

## Practise

<details><summary>What does doubling the number of Euler steps do to the error?</summary>
Roughly halves it, for small enough steps.
</details>

## Key terms

* **Solver:** an algorithm that integrates a differential equation in steps.
