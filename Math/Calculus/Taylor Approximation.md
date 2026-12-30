A **Taylor approximation** replaces a function near a point with a polynomial that matches its value, slope, curvature and so on. It is how calculators evaluate functions and how optimisation methods reason about a loss.

**You need:** [[Higher Derivatives and Curvature]], [[Polynomials and Quadratics]] and [[Sequences and Series]].

## Match one derivative at a time

Around a:

f(x) ≈ f(a) + f′(a)(x − a) + f″(a)(x − a)²/2! + f‴(a)(x − a)³/3! + …

The factorials cancel what repeated differentiation of powers produces, so each term fixes one derivative without spoiling the others.

```bench
id: taylor-adder
title: Add terms one at a time
fallback: Add terms of a Taylor polynomial and watch it hug the true curve over a wider range.
```

**Try this**

1. Add terms of the sine series one at a time.
2. Move far from the centre. Does more always help nearby first?

## eˣ near 0

All derivatives of eˣ are 1 at 0, so eˣ = 1 + x + x²/2 + x³/6 + …

```python
from math import exp, factorial
for x in (0.1, 1, 3):
    approx = [sum(x ** k / factorial(k) for k in range(n + 1)) for n in (1, 2, 4, 8)]
    print(f"x={x}:", [round(v, 4) for v in approx], "true", round(exp(x), 4))
```

```output
x=0.1: [1.1, 1.105, 1.1052, 1.1052] true 1.1052
x=1: [2.0, 2.5, 2.7083, 2.7183] true 2.7183
x=3: [4.0, 8.5, 16.375, 20.0092] true 20.0855
```

Close to the centre two terms do well; further out, many are needed.

## Reading the columns

At x = 0.1 the second approximation is already right to three decimals. At x = 3 two terms give 8.5 against a true 20.1. An approximation is a local promise: it says nothing about how far it can be trusted.

## Not every series converges everywhere

1/(1 − x) = 1 + x + x² + … only for |x| < 1.

## In optimisation

* Using the first-order term gives **gradient descent**: trust the slope for a short step.
* Adding the second gives **Newton's method**: jump to the bottom of the fitted bowl.
* Gradient-boosted trees such as XGBoost use a second-order approximation of the loss to choose splits.

## Practise

<details><summary>What is the second-order approximation of cos x near 0?</summary>
1 − x²/2.
</details>

## Key terms

* **Taylor series:** the polynomial expansion from derivatives at one point.
* **First-order approximation:** value plus slope times step.
