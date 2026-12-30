A **variable** is a letter standing for a number that can change or is not yet known. An **expression** combines variables, numbers and operations into a calculation. Every model is an expression: put numbers in, get a number out.

**You need:** [[Order of Operations and Properties]] and [[Reading Math Notation]].

## One rule for every case

Instead of "a plan with 10 gigabytes costs 17", write

```text
cost = 12 + 0.5g
```

and every case is covered. In `12 + 0.5g`, the **terms** are 12 and 0.5g, the **coefficient** of g is 0.5, and 12 is a **constant**.

## Why letters

Arithmetic answers one question at a time. A letter lets you state the whole pattern once and then work with the pattern itself: rearrange it, solve it backwards or hand it to a computer.

## Simplifying

**Like terms**, with the same variable part, combine: 3x + 2x = 5x. Unlike terms do not: 2x + 3y stays as it is. The distributive property expands and factors:

(x + 3)(x + 2) = x² + 2x + 3x + 6 = x² + 5x + 6

A quick test of any rearrangement is to try a number. If the two sides differ for even one value, the step was wrong.

```python
import random
def same(f, g, trials=100):
    return all(abs(f(x) - g(x)) < 1e-9 for x in (random.uniform(-5, 5) for _ in range(trials)))

print(same(lambda x: (x + 3) * (x + 2), lambda x: x**2 + 5*x + 6))
print(same(lambda x: (x + 3) ** 2,      lambda x: x**2 + 9))
```

```output
True
False
```

Agreement at many points is strong evidence, though not a proof; a single disagreement is a disproof.

## Inputs and parameters

In a model such as ŷ = w₁x₁ + w₂x₂ + b, the letters play different parts. The x's are **inputs**, different for each example. The w's and b are **parameters**, fixed once training is over. During training the roles swap: the data are known and the parameters are the unknowns.

```python
def predict(x, w, b):
    return sum(wi * xi for wi, xi in zip(w, x)) + b

w, b = [2.0, -1.0], 0.5
for x in ([1, 1], [3, 2], [0, 4]):
    print(x, "->", predict(x, w, b))
```

```output
[1, 1] -> 1.5
[3, 2] -> 4.5
[0, 4] -> -3.5
```

## Practise

<details><summary>Simplify 4x + 3 + 2x − 1.</summary>
6x + 2.
</details>

<details><summary>Evaluate x² − 3x for x = −2.</summary>
4 + 6 = 10. Put brackets round a negative value: (−2)².
</details>

<details><summary>Factor 6a + 9b.</summary>
3(2a + 3b).
</details>

## Key terms

* **Variable:** a symbol for a number that varies or is unknown.
* **Coefficient:** the number multiplying a variable.
* **Parameter:** a number that fixes which particular rule is meant.
