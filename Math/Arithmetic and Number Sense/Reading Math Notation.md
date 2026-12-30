Mathematics is written in shorthand: letters stand for quantities and a few symbols for operations. Once you can read a formula aloud, and write it as a loop, it stops being a wall.

**You need:** [[Order of Operations and Properties]].

## Common symbols

| Symbol | Read it as | Symbol | Read it as |
| --- | --- | --- | --- |
| ≈ | is about | ∝ | is proportional to |
| ≤, ≥ | at most, at least | ≠ | is not |
| ∈ | is in (a set) | ∀ | for every |
| ∑ | add up | ∏ | multiply together |
| → | maps to, or tends to | ∞ | without bound (not a number) |
| := | is defined as | ∣ | given, or such that |

## Letters and decorations

* **Subscripts** pick an item: xᵢ is the i-th x.
* **Superscripts** are usually powers, but x⁽²⁾ often means the second example.
* **ŷ** ("y-hat") is an estimate or prediction, **x̄** ("x-bar") an average.
* **Bold lower case** is usually a vector, **bold capital** a matrix (see [[Scalars and Vectors]]).

| Greek | Name | Often means |
| --- | --- | --- |
| α, η | alpha, eta | step size or learning rate |
| β, γ | beta, gamma | coefficients, discount factor |
| ε | epsilon | a tiny number |
| θ | theta | the parameters of a model |
| λ | lambda | strength of a penalty, or an eigenvalue |
| μ, σ | mu, sigma | mean, standard deviation |
| Δ, ∇ | delta, nabla | a change, the gradient |

These are habits, not laws: σ is also used for the sigmoid function. Read the definitions near a formula.

## How to approach a new formula

Do not try to take it in at once. Name each letter and what kind of thing it is, a number, a list or a table. Then find the innermost expression and work outwards, saying each step in words.

## A formula as a loop

∑ means a loop that adds; ∏ means a loop that multiplies.

```text
ŷ = ∑ wᵢ xᵢ + b        for i from 1 to n
```

"y-hat equals the sum, for i from 1 to n, of w-i times x-i, then plus b."

```python
import math
w, x, b = [2, 1, 0.5], [4, 3, 2], 1
total = 0
for i in range(len(w)):
    total += w[i] * x[i]
print(total + b, sum(wi * xi for wi, xi in zip(w, x)) + b)
print(sum(i ** 2 for i in range(1, 5)), math.prod(range(1, 5)))
```

```output
13.0 13.0
30 24
```

## Reading a harder one

Mean squared error:

```text
MSE = (1/n) ∑ (yᵢ − ŷᵢ)²
```

Work from the inside out. For each example, take the truth minus the prediction, square it, add these up, and divide by how many there are.

```python
y, y_hat = [3, 5, 2], [2, 5, 4]
print(round(sum((a - b) ** 2 for a, b in zip(y, y_hat)) / len(y), 4))
```

```output
1.6667
```

That method works for almost any formula: find what each letter is, read from the innermost part out, and try it on three small numbers.

## argmax and max

`max` gives the largest value; `argmax` gives **where** it occurs.

```python
scores = {"cat": 0.2, "dog": 0.7, "bird": 0.1}
print(max(scores.values()), max(scores, key=scores.get))
```

```output
0.7 dog
```

## Quick check

<details><summary>Write "the average of the squares of x" with a sum.</summary>
(1/n) ∑ xᵢ². It differs from the square of the average.
</details>

## Key terms

* **Summation (∑):** adding a term for each value of an index.
* **argmax:** the input that gives the largest output.
