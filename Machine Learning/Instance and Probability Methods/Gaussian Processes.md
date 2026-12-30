A **Gaussian process** predicts a value **and** how sure it is. It treats the unknown function's values at any set of inputs as jointly normal, with a kernel saying how strongly two inputs' values move together.

**You need:** [[Kernel Methods]] and [[Multivariate Gaussian]].

## The idea

Before data: every smooth function consistent with the kernel is plausible. After data: only those passing near the observations. Conditioning a joint Gaussian gives the answer in closed form:

$$\mu_* = K_*^{\mathsf T}(K + \sigma^2 I)^{-1}y, \qquad \Sigma_* = K_{**} - K_*^{\mathsf T}(K + \sigma^2 I)^{-1}K_*$$

## In code

```python
import numpy as np
def k(a, b, length=1.0):
    return np.exp(-0.5 * ((a[:, None] - b[None]) / length) ** 2)

x = np.array([-3.0, -2, -1, 2.5])
y = np.sin(x)
Kxx = k(x, x) + 1e-6 * np.eye(len(x))
for q in (-2.0, -1.5, 0.5, 2.5, 8.0):
    s = k(x, np.array([q]))[:, 0]
    mean = s @ np.linalg.solve(Kxx, y)
    var = 1 - s @ np.linalg.solve(Kxx, s)
    print(f"x={q:5}  predict {mean:6.2f}  uncertainty {np.sqrt(max(var, 0)):.2f}  true {np.sin(q):6.2f}")
```

```output
x= -2.0  predict  -0.91  uncertainty 0.00  true  -0.91
x= -1.5  predict  -1.01  uncertainty 0.13  true  -1.00
x=  0.5  predict  -0.05  uncertainty 0.91  true   0.48
x=  2.5  predict   0.60  uncertainty 0.00  true   0.60
x=  8.0  predict   0.00  uncertainty 1.00  true   0.99
```

![A predicted curve passing through observed points, with a band that narrows at the data and widens in gaps.](_figures/gp.svg)

Near data the uncertainty is small. Far away it returns to the prior, and the prediction to zero: the model says it does not know.

## Choosing the kernel

The length scale sets how quickly the function may vary. It is usually chosen by maximising the probability of the observed data.

## Where it is used

**Bayesian optimisation**, which picks the next experiment or hyperparameter setting where the prediction is good or very uncertain; small scientific datasets; sensor interpolation.

## Limits

Cost grows as n³, so beyond some thousands of points approximations are needed. Uncertainty is only as good as the kernel's assumptions.

## Sources

* Carl Rasmussen and Christopher Williams, [Gaussian Processes for Machine Learning](https://gaussianprocess.org/gpml/), 2006.

## Practise

<details><summary>The predictive mean looks like which method?</summary>
Kernel ridge regression.
</details>

## Key terms

* **Gaussian process:** a distribution over functions.
* **Length scale:** how far influence reaches.
