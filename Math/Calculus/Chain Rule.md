The **chain rule** differentiates one function inside another: rates multiply along the chain. A neural network is a long chain, and backpropagation is this rule applied carefully.

**You need:** [[Derivative Rules]] and [[Composition and Inverses]].

## Gears

If u turns 3 times as fast as x, and y turns 2 times as fast as u, then y turns 6 times as fast as x:

**dy/dx = dy/du × du/dx**

## Why

Near a point, each function acts like multiplication by its slope. A nudge Δx makes Δu ≈ g′(x)Δx, which makes Δy ≈ f′(u)Δu = f′(g(x)) g′(x) Δx. So

(f(g(x)))′ = f′(g(x)) · g′(x)

The outer slope is taken **at the inner value**.

## Worked

y = (3x + 1)². Outer u², inner 3x + 1. So y′ = 2(3x + 1) × 3 = 18x + 6.

## Long chains

Multiply all the local slopes. Keeping the intermediate values from a forward pass makes this cheap.

```python
from math import exp
sigmoid = lambda z: 1 / (1 + exp(-z))

x, w, b, y = 1.5, 0.8, -0.5, 1.0
# forward
z = w * x + b
p = sigmoid(z)
loss = (p - y) ** 2
# backward
dloss_dp = 2 * (p - y)
dp_dz = p * (1 - p)
dz_dw = x
grad = dloss_dp * dp_dz * dz_dw
print(round(loss, 6), round(grad, 6))

f = lambda w: (sigmoid(w * x + b) - y) ** 2
print(round((f(w + 1e-6) - f(w - 1e-6)) / 2e-6, 6))
```

```output
0.110099 -0.220701
-0.220701
```

That is one neuron, trained by hand.

## Why early layers can stall

Each layer contributes one factor to the product. Twenty factors of at most 0.25 leave about 1e-12 of the signal. The early weights are told almost nothing about how to change.

## Several paths

If x affects y through more than one route, **add** the routes: dy/dx = ∂y/∂u · du/dx + ∂y/∂v · dv/dx.

## Vanishing and exploding

A product of many factors below 1 shrinks towards zero; many above 1 blow up.

```python
for slope in (0.25, 1.0, 1.5):
    print(slope, f"{slope ** 30:.3g}")
```

```output
0.25 8.67e-19
1.0 1
1.5 1.92e+05
```

Sigmoid's slope is at most 0.25, which is why long chains of sigmoids learn slowly in their early layers.

## Practise

<details><summary>Differentiate (x² + 1)³.</summary>
3(x² + 1)² × 2x.
</details>

## Key terms

* **Chain rule:** multiply the derivatives of the outer and inner functions.
* **Backpropagation:** the chain rule applied from the output backwards.
