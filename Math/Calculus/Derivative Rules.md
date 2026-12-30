A handful of rules differentiate almost anything, so the limit need not be taken each time. Each comes straight from the definition, and seeing where they come from makes them hard to forget.

**You need:** [[Derivatives]] and [[Exponents and Roots]].

## Constants and sums

A constant does not change, so its derivative is 0. Differences add and scale, so (cf)′ = cf′ and (f + g)′ = f′ + g′.

## Powers

Expand (x + h)ⁿ. The first term is xⁿ, the next n xⁿ⁻¹h, and every other term has h² or more. Subtract xⁿ, divide by h, let h → 0:

**(xⁿ)′ = n xⁿ⁻¹**

The same formula holds for negative and fractional powers: √x has derivative 1/(2√x).

## Reading the check

Each rule's answer matches the numerical estimate to five decimals. Get into the habit of checking a derivative you worked out by hand in exactly this way; it takes three lines and catches sign and factor errors.

## Products

A rectangle with sides f and g has area fg. Grow x a little: the area gains a strip f·Δg, a strip g·Δf and a tiny corner Δf·Δg, which vanishes in the limit.

**(fg)′ = f′g + fg′**

## Quotients

Write q = f/g, so f = qg. Then f′ = q′g + qg′, and solving gives **(f/g)′ = (f′g − fg′)/g²**.

## Check any rule numerically

```python
def slope(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)

x = 2.0
checks = {
    "x^5":        (lambda t: t ** 5,              5 * x ** 4),
    "sqrt(x)":    (lambda t: t ** 0.5,            0.5 / x ** 0.5),
    "x^2 (x+1)":  (lambda t: t * t * (t + 1),     2 * x * (x + 1) + x * x),
    "x/(x+1)":    (lambda t: t / (t + 1),         1 / (x + 1) ** 2),
}
for name, (f, rule) in checks.items():
    print(f"{name:10} rule {rule:9.5f}  numeric {slope(f, x):9.5f}")
```

```output
x^5        rule  80.00000  numeric  80.00000
sqrt(x)    rule   0.35355  numeric   0.35355
x^2 (x+1)  rule  16.00000  numeric  16.00000
x/(x+1)    rule   0.11111  numeric   0.11111
```

## Using them

f(x) = 3x² + 4x − 7 has f′(x) = 6x + 4, zero at x = −2/3, the bottom of the parabola.

## Practise

<details><summary>Differentiate (x² + 1)(x − 2).</summary>
2x(x − 2) + (x² + 1) = 3x² − 4x + 1.
</details>

<details><summary>Differentiate 1/x.</summary>
−1/x².
</details>

## Key terms

* **Power rule:** (xⁿ)′ = n xⁿ⁻¹.
* **Product rule:** (fg)′ = f′g + fg′.
