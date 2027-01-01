A **Gaussian mixture** says the data came from several bell-shaped groups, and gives each point a probability of belonging to each. **EM** fits it.

**You need:** [[k-Means Clustering]], [[Continuous Distributions]] and [[Maximum Likelihood]].

## Soft membership

k-means insists every point belongs to one group. A point halfway between two groups is better described as half in each, and a mixture model does that.

## The model

$$p(x) = \sum_{k} \pi_k\, \mathcal N(x; \mu_k, \sigma_k^2), \qquad \sum_k \pi_k = 1$$

If we knew which group made each point, fitting would be easy. If we knew the groups, assigning would be easy. EM alternates.

* **E step:** responsibility rᵢₖ = πₖN(xᵢ; μₖ, σₖ²) / p(xᵢ).
* **M step:** with Nₖ = Σᵢ rᵢₖ, set μₖ to the r-weighted mean, σₖ² to the r-weighted variance, πₖ = Nₖ/n.

## Why it works

For any distribution q over the hidden labels, [[Jensen's Inequality]] gives a **lower bound** on the log-likelihood ([[Evidence Lower Bound]]). The E step makes the bound touch the true value; the M step raises the bound. So the likelihood never falls (Dempster, Laird and Rubin, 1977).

## In code

```python
import numpy as np
rng = np.random.default_rng(0)
x = np.r_[rng.normal(-2, 1.0, 300), rng.normal(3, 1.5, 200)]

pi, mu, var = np.array([0.5, 0.5]), np.array([-0.1, 0.1]), np.array([4.0, 4.0])
previous = -np.inf
for step in range(1, 101):
    joint = pi * np.exp(-0.5 * (x[:, None] - mu) ** 2 / var) / np.sqrt(2 * np.pi * var)
    total = joint.sum(axis=1)
    loglik = np.log(total).sum()
    assert loglik >= previous - 1e-9                   # never falls
    r = joint / total[:, None]                         # E step
    N = r.sum(axis=0)                                  # M step
    pi, mu = N / len(x), (r * x[:, None]).sum(axis=0) / N
    var = (r * (x[:, None] - mu) ** 2).sum(axis=0) / N
    if step in (1, 5, 20, 100):
        print(f"step {step:3}  loglik {loglik:8.1f}  means {np.round(mu, 2)}  sd {np.round(np.sqrt(var), 2)}  weights {np.round(pi, 2)}")
    previous = loglik
```

```output
step   1  loglik  -1278.8  means [-0.22  0.16]  sd [2.7  2.79]  weights [0.5 0.5]
step   5  loglik  -1215.1  means [-0.36  0.3 ]  sd [2.62 2.84]  weights [0.5 0.5]
step  20  loglik  -1103.8  means [-2.18  2.53]  sd [0.92 1.87]  weights [0.54 0.46]
step 100  loglik  -1092.5  means [-2.07  3.  ]  sd [0.99 1.43]  weights [0.6 0.4]
```

The truth was means −2 and 3, spreads 1 and 1.5, weights 0.6 and 0.4.

```bench
id: gaussian-mixture-em
title: Soft clusters
fallback: Step through EM and watch the bell curves move to fit the points.
```

## Reading the iterations

At step 1 the two components are nearly identical. By step 20 the means have separated to −2.18 and 2.53, and by 100 they are close to the truth. The log-likelihood rises at every step, as the theory guarantees.

## Cautions

* Results depend on the start; run several.
* A component can collapse onto one point, sending likelihood to infinity; put a floor on the variance.
* Choose the number of components with held-out likelihood or a penalty such as BIC.

k-means is the limit of EM with equal, shrinking variances and hard assignment.

## Practise

<details><summary>A point halfway between two identical components: responsibilities?</summary>
0.5 and 0.5.
</details>

## Key terms

* **Responsibility:** the probability that a component produced a point.
* **Latent variable:** something unobserved, here the group.
