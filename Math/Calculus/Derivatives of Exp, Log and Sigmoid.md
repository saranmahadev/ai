The exponential, the logarithm and the sigmoid carry most of machine learning, and their derivatives are unusually tidy. Together they explain why the gradient of the standard classification loss is just "prediction minus truth".

**You need:** [[Derivative Rules]], [[Chain Rule]] and [[Exponential and Logarithmic Functions]].

## The exponential

(e^(x+h) − eˣ)/h = eˣ · (eʰ − 1)/h → eˣ, using the limit (eʰ − 1)/h → 1. So **eˣ is its own derivative**.

For another base, bˣ = e^(x ln b), so its derivative is bˣ ln b.

## The logarithm

y = ln x means e^y = x. Differentiate both sides with respect to x: e^y · y′ = 1, so **y′ = 1/x**.

## The sigmoid

σ(x) = 1/(1 + e^(−x)) = (1 + e^(−x))^(−1). By the chain rule:

σ′ = e^(−x)/(1 + e^(−x))² = **σ(x)(1 − σ(x))**

The output alone gives the slope. It peaks at 1/4 when σ = 1/2.

## Why these three keep appearing

The exponential makes any score positive, the logarithm undoes it and turns products of probabilities into sums, and the sigmoid squeezes a score into 0 to 1. Their derivatives are cheap, using values already computed.

## The cancellation that matters

For a yes/no label y and prediction p = σ(z), the **cross-entropy** loss is L = −[y ln p + (1 − y) ln(1 − p)].

dL/dp = (p − y)/(p(1 − p)), and dp/dz = p(1 − p). Multiply:

**dL/dz = p − y**

```python
from math import exp, log
sigmoid = lambda z: 1 / (1 + exp(-z))

def loss(z, y, kind):
    p = sigmoid(z)
    if kind == "cross-entropy":
        return -(y * log(p) + (1 - y) * log(1 - p))
    return (p - y) ** 2

for z in (-6, -2, 0, 2):
    slopes = [(loss(z + 1e-6, 1, k) - loss(z - 1e-6, 1, k)) / 2e-6 for k in ("cross-entropy", "squared")]
    print(f"z={z:2}  p={sigmoid(z):.4f}  cross-entropy slope {slopes[0]:8.4f}   squared-error slope {slopes[1]:8.4f}")
```

```output
z=-6  p=0.0025  cross-entropy slope  -0.9975   squared-error slope  -0.0049
z=-2  p=0.1192  cross-entropy slope  -0.8808   squared-error slope  -0.1850
z= 0  p=0.5000  cross-entropy slope  -0.5000   squared-error slope  -0.2500
z= 2  p=0.8808  cross-entropy slope  -0.1192   squared-error slope  -0.0250
```

At z = −6 the model is confidently wrong. Cross-entropy still pushes hard; squared error has almost gone flat. This is why classifiers use cross-entropy.

## Practise

<details><summary>Differentiate ln(1 + eˣ).</summary>
eˣ/(1 + eˣ) = σ(x). Softplus has the sigmoid as its slope.
</details>

## Key terms

* **Cross-entropy:** minus the log of the probability given to the truth.
