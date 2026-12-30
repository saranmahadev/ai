A model that is flexible enough can fit anything, including the noise. It then looks excellent on the data it was fitted to and fails on new data.

**You need:** [[Polynomials and Quadratics]], [[Least Squares]] and [[Estimation and Bias]].

## See it

```python
import numpy as np
rng = np.random.default_rng(1)
truth = lambda x: np.sin(2 * x)
x, x_new = np.sort(rng.uniform(-2, 2, 20)), rng.uniform(-2, 2, 2000)
y, y_new = truth(x) + rng.normal(0, 0.3, 20), truth(x_new) + rng.normal(0, 0.3, 2000)

for degree in (1, 3, 5, 9, 15):
    fit = np.polynomial.Polynomial.fit(x, y, degree)
    print(f"degree {degree:2}  train {np.mean((fit(x) - y) ** 2):.3f}   new {np.mean((fit(x_new) - y_new) ** 2):.3f}")
```

```output
degree  1  train 0.331   new 0.524
degree  3  train 0.050   new 0.126
degree  5  train 0.036   new 0.103
degree  9  train 0.032   new 0.908
degree 15  train 0.003   new 67946.523
```

Training error only falls. Error on new data falls, then rises.

```bench
id: polynomial-overfit
title: Fit polynomials to noisy points
fallback: Raise the degree of a polynomial and compare the error on the fitted points and on new ones.
```

**Try this**

1. Raise the degree one step at a time.
2. At a high degree, add data and watch the curve calm down.

## Reading the degrees

Training error goes from 0.331 to 0.003 as the degree rises. Error on new data is best at degree 5 (0.103) and at 15 is 67,946: the curve passes near every training point and swings wildly between them.

## Why

Expected error = bias² + variance + noise. A stiff model misses the pattern (bias). A loose one follows each sample (variance). The noise is a floor that no model passes. See [[Estimation and Bias]].

## Remedies

More data, a simpler model, a penalty on large weights (**regularisation**), and honest measurement: hold data out, or use **cross-validation**.

Very large neural networks can behave differently: error may fall again beyond the point of fitting the training data exactly (**double descent**), taken up in [[Deep Learning]].

## Practise

<details><summary>Training error 0.01, test error 0.40. What would you try?</summary>
More data, stronger regularisation or a simpler model.
</details>

## Key terms

* **Overfitting:** fitting noise as if it were pattern.
* **Generalisation:** performance on new data.
