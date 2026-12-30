A function is **continuous** at a point when the limit there exists and equals the function's value: no jump, no hole. A small change of input gives a small change of output. Gradient-based learning leans on this.

**You need:** [[Limits]] and [[Functions]].

## Three conditions

f(a) is defined, the limit at a exists, and the two are equal.

| Failure | Example |
| --- | --- |
| jump | a step function at its threshold |
| hole | (x² − 1)/(x − 1) at 1 |
| blow-up | 1/x at 0 |

Polynomials, exponentials, sine and cosine are continuous everywhere, and so are sums, products and compositions of continuous functions.

## Continuous is not the same as smooth

|x| and ReLU are continuous, but have a corner at 0, where no single slope exists. Every differentiable function is continuous, not the other way round.

## Drawing without lifting the pen

A continuous function is one you can draw in a single stroke, at least informally. If a small turn of a weight could make the loss jump, the slope nearby would tell you nothing about what happens next.

## Why a model needs it

Accuracy, as a function of a weight, is a staircase. It stays flat and then jumps, so its slope is zero or undefined and gives no direction. Training uses a smooth stand-in, a **loss**.

```python
from math import exp
points = [(-2.0, 0), (-0.5, 0), (0.6, 1), (1.5, 1)]
sigmoid = lambda z: 1 / (1 + exp(-z))

for w in (0.5, 1.0, 1.01, 2.0):
    right = sum((w * x > 0) == bool(y) for x, y in points)
    loss = sum((sigmoid(w * x) - y) ** 2 for x, y in points)
    print(f"w={w:4}  correct {right}/4   loss {loss:.4f}")
```

```output
w= 0.5  correct 4/4   loss 0.5480
w= 1.0  correct 4/4   loss 0.3156
w=1.01  correct 4/4   loss 0.3124
w= 2.0  correct 4/4   loss 0.1285
```

The count of correct answers does not move. The loss does, and so it can say which way to go.

## A theorem to lean on

A continuous function that is negative at one end of an interval and positive at the other is zero somewhere between (the **intermediate value theorem**). Bisection relies on it.

## Practise

<details><summary>Is a decision tree's prediction a continuous function of its input?</summary>
No: it jumps as an input crosses a split.
</details>

## Key terms

* **Continuous:** no jumps or holes.
* **Differentiable:** having a slope; stronger than continuity.
