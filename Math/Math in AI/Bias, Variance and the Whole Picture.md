Error on new data has three sources: **bias** (the model cannot express the pattern), **variance** (it depends too much on the particular sample) and **noise** (nothing can predict it).

**You need:** [[Estimation and Bias]], [[Overfitting in Statistics]], [[Variance and Standard Deviation]] and [[Regularization as a Constraint]].

## The decomposition

For a fixed input, over many training sets:

$$E\big[(y - \hat f)^2\big] = \underbrace{(E[\hat f] - f)^2}_{\text{bias}^2} + \underbrace{\mathrm{Var}(\hat f)}_{\text{variance}} + \underbrace{\sigma^2}_{\text{noise}}$$

It follows from the split in [[Estimation and Bias]], plus the noise in y, which is independent of the model.

## Measure it

Fit polynomials to 200 different noisy samples of the same curve.

```python
import numpy as np
rng = np.random.default_rng(0)
truth = lambda x: np.sin(2.5 * x)
x_test = np.linspace(-0.9, 0.9, 41)
x_train = np.linspace(-1, 1, 15)
noise = 0.3

for degree in (0, 1, 3, 5, 9, 12):
    fits = []
    for _ in range(200):
        y = truth(x_train) + rng.normal(0, noise, len(x_train))
        fits.append(np.polynomial.Polynomial.fit(x_train, y, degree)(x_test))
    fits = np.array(fits)
    bias2 = np.mean((fits.mean(axis=0) - truth(x_test)) ** 2)
    variance = np.mean(fits.var(axis=0))
    print(f"degree {degree:2}   bias² {bias2:.3f}   variance {variance:.3f}   total {bias2 + variance + noise ** 2:.3f}")
```

```output
degree  0   bias² 0.608   variance 0.006   total 0.704
degree  1   bias² 0.073   variance 0.010   total 0.173
degree  3   bias² 0.001   variance 0.020   total 0.111
degree  5   bias² 0.000   variance 0.029   total 0.119
degree  9   bias² 0.000   variance 0.057   total 0.147
degree 12   bias² 0.001   variance 0.162   total 0.252
```

```bench
id: bias-variance
title: The bias–variance trade-off
fallback: Raise the degree of fits to many noisy samples and watch bias fall and variance rise.
```

## Reading the table

Degree 0 has bias² 0.608: a flat line cannot follow the curve. Degree 12 has tiny bias but variance 0.162. The total is lowest at degree 3, about 0.111, of which the noise is an unavoidable floor near 0.09.

## What to do

| Sign | Likely cause | Try |
| --- | --- | --- |
| training and test error both high | bias | richer model, better features |
| training low, test high | variance | more data, regularise, average models |
| both near the noise level | noise | better data |

Very large networks complicate the picture ([[Overfitting in Statistics]]), but the sources of error remain.

## The whole course

**Linear algebra** holds the data and the model. **Calculus** and **optimisation** fit it. **Probability** and **information theory** define good predictions. **Statistics** says how far to trust a result, and **numerical computing** keeps the arithmetic honest. [[Machine Learning]] is next.

## Practise

<details><summary>Can more data reduce bias?</summary>
Not for a model that cannot express the pattern.
</details>

## Key terms

* **Bias:** error of the average model.
* **Variance:** spread of models across training sets.
