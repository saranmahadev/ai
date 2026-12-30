When you cannot sample a distribution directly, sample an easier one and correct for the difference: by **throwing some draws away**, or by **weighting** them.

**You need:** [[Sampling and Monte Carlo]].

## Rejection sampling

Cover the target density p with M times a proposal q that you can sample. Draw x from q, then keep it with probability p(x)/(M q(x)).

![A two-humped density under a flat ceiling; points under the curve are accepted and points between the curve and the ceiling rejected.](_figures/rejection.svg)

Kept points are exactly distributed as p. On average a fraction 1/M survives.

```python
import numpy as np
rng = np.random.default_rng(0)
target = lambda x: 6 * x * (1 - x)           # a density on 0..1, peak 1.5
x = rng.random(200_000)                      # uniform proposal
keep = rng.random(x.size) * 1.5 < target(x)
s = x[keep]
print(round(float(keep.mean()), 3), round(float(s.mean()), 3), round(float(s.var()), 4))
```

```output
0.667 0.5 0.0499
```

In high dimensions M usually grows exponentially, and almost everything is rejected.

## Importance sampling

Keep every draw from q and weight it:

$$E_p[g(X)] = E_q\!\left[g(X)\,\frac{p(X)}{q(X)}\right]$$

This is just rewriting the sum. It can reduce error enormously by sampling where it matters. Estimate the chance that a standard normal exceeds 4:

```python
from math import erf, sqrt
truth = 0.5 * (1 - erf(4 / sqrt(2)))
n = 100_000
plain = np.mean(rng.normal(size=n) > 4)
y = rng.normal(4, 1, size=n)                               # sample around the region of interest
weights = np.exp(-y ** 2 / 2) / np.exp(-(y - 4) ** 2 / 2)  # p / q
print(f"true {truth:.3e}   plain {plain:.3e}   importance {np.mean((y > 4) * weights):.3e}")
```

```output
true 3.167e-05   plain 4.000e-05   importance 3.188e-05
```

## Reading the effective sample size

With a proposal centred correctly all 100,000 draws count. Shift it by 2 and they are worth about 1,900; by 5 about 4. The estimate then rests on a handful of points.

## The danger

If q is thin where p is not, a few draws get enormous weights and the estimate becomes unreliable. Watch the **effective sample size**, (Σw)²/Σw².

```python
for centre in (0.0, 2.0, 5.0):
    z = rng.normal(centre, 1, size=100_000)
    w = np.exp(-z ** 2 / 2 + (z - centre) ** 2 / 2)
    print(centre, int(w.sum() ** 2 / (w ** 2).sum()))
```

```output
0.0 100000
2.0 1893
5.0 4
```

## In AI

Off-policy reinforcement learning reweights experience gathered by another policy. Speculative decoding in language models uses a rejection rule to keep the large model's distribution while drafting with a small one.

## Practise

<details><summary>With M = 20, how many proposals are needed per accepted sample?</summary>
20 on average.
</details>

## Key terms

* **Rejection sampling:** accept proposals with probability proportional to p/q.
* **Importance weight:** p/q.
