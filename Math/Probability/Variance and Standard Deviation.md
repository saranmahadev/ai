**Variance** is the average squared distance from the mean; the **standard deviation** is its square root, back in the original units. They say how much to expect a value to differ from its average.

**You need:** [[Expectation]] and [[Norms and Distance]].

## Definition and shortcut

With μ = E[X], Var(X) = E[(X − μ)²]. Expand the square and use linearity:

$$\mathrm{Var}(X) = E[X^2] - 2\mu E[X] + \mu^2 = E[X^2] - \mu^2$$

For a die, E[X²] = 91/6, so the variance is 91/6 − 12.25 = 35/12.

## Shifting and scaling

Var(aX + b) = a² Var(X). Adding a constant moves everything together and changes no distance. Multiplying by a scales distances by a, so squared distances by a².

## Sums

$$\mathrm{Var}(X+Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\,\mathrm{Cov}(X,Y)$$

where Cov(X, Y) = E[(X − μx)(Y − μy)]. For independent variables the covariance is zero and **variances add**. Standard deviations do not.

So the average of n independent values with variance σ² has variance σ²/n, and standard deviation σ/√n. Quadrupling the data halves the noise.

```python
import numpy as np
rng = np.random.default_rng(0)
for n in (1, 4, 16, 64):
    means = rng.integers(1, 7, size=(200_000, n)).mean(axis=1)
    print(n, round(float(means.std()), 3), round(float(np.sqrt(35 / 12 / n)), 3))
```

```output
1 1.708 1.708
4 0.856 0.854
16 0.427 0.427
64 0.213 0.213
```

## Reading the table

The measured spread of averages goes 1.708, 0.854, 0.427, 0.213 as n goes 1, 4, 16, 64: each fourfold increase in data halves it, matching σ/√n almost exactly.

## Sample variance

From data, dividing by n − 1 instead of n corrects for having measured distances from the sample's own mean. NumPy divides by n unless you pass `ddof=1`.

```python
data = np.array([2.0, 4, 4, 4, 5, 5, 7, 9])
print(data.mean(), data.var(), round(float(data.var(ddof=1)), 4))
```

```output
5.0 4.0 4.5714
```

## A guarantee without knowing the distribution

**Chebyshev's inequality**: the chance of being k or more standard deviations from the mean is at most 1/k².

## In AI

Initialisation schemes choose weight variances so that signals neither grow nor shrink from layer to layer, and the noise of a mini-batch gradient falls as σ/√(batch size).

## Practise

<details><summary>X and Y are independent, each with standard deviation 3. What is that of X + Y?</summary>
√(9 + 9) ≈ 4.24, not 6.
</details>

## Key terms

* **Variance:** mean squared deviation.
* **Standard deviation:** its square root.
