A **linear function** y = mx + b draws a straight line: m is the **slope**, how much y changes for each step in x, and b the **intercept**, its value at x = 0. It is the simplest model and a part of almost every larger one.

**You need:** [[Functions]] and [[Graphs and Transformations]].

## Slope and intercept

m = (y₂ − y₁)/(x₂ − x₁), rise over run. Through (1, 3) and (4, 9): m = 6/3 = 2, and from 3 = 2 × 1 + b we get b = 1.

![A line through the points 1, 3 and 4, 9 with the run of 3 and the rise of 6 marked.](_figures/slope.svg)

The slope carries units and meaning. In price = 2.2 × size + 35 (thousands, m²), each extra square metre adds 2.2 thousand.

## What "linear" buys

Equal steps in the input give equal steps in the output, everywhere. So two points determine the line, and the effect of one input does not depend on the values of the others. Both are strong assumptions.

## Several inputs

y = w₁x₁ + w₂x₂ + b. Each weight is the change in y when its input rises by one **and the others stay put**.

```python
def price(size, age):
    return 2.2 * size - 0.8 * age + 50

print(round(price(90, 10), 1), round(price(91, 10) - price(90, 10), 1), round(price(90, 11) - price(90, 10), 1))
```

```output
240.0 2.2 -0.8
```

Two cautions. The size of a weight depends on the input's units, so weights cannot be compared without care. And a weight describes the fitted pattern, not what would happen if you changed the world.

## Linear and affine

Strictly, mathematicians call mx **linear** (doubling the input doubles the output) and mx + b **affine**. Machine learning usually says "linear" for both.

## Fitting by hand and by formula

With more than two points no line passes through them all. **Least squares** picks the line with the smallest total squared miss, and for one input it has a formula.

```python
xs, ys = [1, 2, 3, 4], [3.1, 4.8, 7.2, 8.9]
mx, my = sum(xs) / 4, sum(ys) / 4
m = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
b = my - m * mx
print(f"y = {m:.2f} x + {b:.2f}")
```

```output
y = 1.98 x + 1.05
```

[[Least Squares]] derives it for any number of inputs.

## The limit

Stacking linear functions gives only another linear function: 2(3x + 1) + 4 = 6x + 6. To bend, something non-linear must sit between them; see [[Functions AI Loves]].

## Practise

<details><summary>Where do y = 2x + 1 and y = −x + 7 cross?</summary>
2x + 1 = −x + 7 gives x = 2, y = 5.
</details>

## Key terms

* **Slope:** change in output per unit change in input.
* **Intercept:** the output when the input is zero.
* **Affine:** linear plus a constant.
