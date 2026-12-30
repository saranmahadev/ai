**Composition** feeds one function's output into another, g(f(x)). An **inverse** undoes a function, so that f⁻¹(f(x)) = x. A deep network is one long composition.

**You need:** [[Functions]] and [[Equations and Solving]].

## Chaining

(g ∘ f)(x) = g(f(x)), read "g after f": the inside runs first. Order matters. With f(x) = 2x + 3 and g(x) = x²: g(f(2)) = 49, while f(g(2)) = 11.

```python
def compose(*functions):
    def chained(x):
        for f in functions:        # applied in the order listed
            x = f(x)
        return x
    return chained

double_add = lambda x: 2 * x + 3
square = lambda x: x * x
print(compose(double_add, square)(2), compose(square, double_add)(2))
```

```output
49 11
```

A three-layer network is compose(layer₁, layer₂, layer₃). Training it needs the slope of a composition, which is the [[Chain Rule]].

## Reading the two outputs

Doubling and adding 3, then squaring, turns 2 into 49. Squaring first turns it into 11. The same two steps in a different order are a different function.

## Undoing

To invert y = 2x + 3, solve for x: x = (y − 3)/2. Undo the steps in **reverse order**, as you would take off shoes before socks.

An inverse exists only if no two inputs give the same output (the function is **one-to-one**) and you only ask about outputs that occur. x² is not invertible on all numbers, but on x ≥ 0 its inverse is √x. The graphs of f and f⁻¹ mirror each other in the line y = x.

| Function | Inverse | Used for |
| --- | --- | --- |
| eˣ | ln x | turning products into sums |
| sigmoid | logit: ln(p/(1 − p)) | turning a probability back into a score |
| (x − μ)/σ | σz + μ | standardising, then returning to real units |

```python
from math import exp, log
sigmoid = lambda z: 1 / (1 + exp(-z))
logit = lambda p: log(p / (1 - p))
print([round(logit(sigmoid(z)), 6) for z in (-3, 0, 2.5)])
```

```output
[-3.0, 0.0, 2.5]
```

## Information can be lost

Softmax is not invertible: adding the same number to every score gives the same probabilities. ReLU is not either, since every negative input becomes 0. Knowing what a step throws away tells you what later steps cannot recover.

## Practise

<details><summary>Find the inverse of f(x) = (x − 1)/4.</summary>
f⁻¹(y) = 4y + 1.
</details>

<details><summary>Write ln(1 + e^(−x)) as a composition.</summary>
Negate, then exponentiate, then add 1, then take the log.
</details>

## Key terms

* **Composition:** applying one function to the result of another.
* **Inverse:** the function that undoes another.
* **One-to-one:** different inputs always give different outputs.
