An **integral** adds up infinitely many small pieces: the area under a curve, a distance from a speed, a probability from a density. It is the reverse of differentiation.

**You need:** [[Derivatives]], [[Sums and Products]] and [[Areas, Volumes and Scaling]].

## Slices

Cut the region under f from a to b into n strips of width Δx, and add f(x)Δx. As n grows, the total approaches the integral.

```bench
id: area-accumulator
title: Add up the area
fallback: Increase the number of rectangles under a curve and watch their total approach the true area.
```

**Try this**

1. Start with 2 rectangles and double the number repeatedly.
2. Compare the left, right and middle choices.

```python
f = lambda x: x * x
def midpoint(f, a, b, n):
    width = (b - a) / n
    return sum(f(a + (i + 0.5) * width) for i in range(n)) * width

for n in (2, 8, 32, 128):
    print(n, round(midpoint(f, 0, 3, n), 6))
```

```output
2 8.4375
8 8.964844
32 8.997803
128 8.999863
```

## The fundamental theorem

Let F(x) be the area from a up to x. Nudging x by h adds a sliver of area about f(x)h, so **F′ = f**. Therefore

the integral of f from a to b = F(b) − F(a)

for any F whose derivative is f. For x²: F = x³/3, so the area from 0 to 3 is 9.

Area below the axis counts as negative.

## Reading the estimates

With 2 strips the area is 8.44, with 8 it is 8.96 and with 128 it is 8.9999, closing on 9. Each fourfold increase in strips cuts the error about sixteenfold for this midpoint rule.

## When there is no formula

The bell curve e^(−x²) has no elementary antiderivative, so its areas are computed numerically. In many dimensions, grids become impossible and one samples at random instead (**Monte Carlo**).

```python
import random
random.seed(0)
samples = 100_000
estimate = 3 * sum(f(random.uniform(0, 3)) for _ in range(samples)) / samples
print(round(estimate, 3))
```

```output
8.993
```

## In AI

Probabilities of continuous quantities are areas, and an **expected value** is an integral. Training on a random batch is a Monte Carlo estimate of an expected gradient.

## Practise

<details><summary>Find the area under 2x from 1 to 4.</summary>
x² gives 16 − 1 = 15.
</details>

## Key terms

* **Integral:** the accumulated total under a curve.
* **Antiderivative:** a function whose derivative is the given one.
* **Monte Carlo:** estimating by random sampling.
