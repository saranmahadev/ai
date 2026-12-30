**MCMC** builds a Markov chain whose stationary distribution is the one you want, then runs it and collects the states. It needs the target only **up to a constant factor**.

**You need:** [[Sampling and Monte Carlo]] and [[Markov Chains]].

## The problem it solves

A Bayesian posterior is likelihood × prior divided by a sum over every possible parameter. The top is easy to evaluate; the bottom is usually not.

## Metropolis–Hastings

From state x, propose y. With a symmetric proposal, accept with probability min(1, p(y)/p(x)); otherwise stay at x. The unknown constant cancels in the ratio. (Metropolis and colleagues, 1953; generalised by Hastings, 1970.)

**Why it works.** The flow from x to y equals the flow from y to x (**detailed balance**): p(x) × min(1, p(y)/p(x)) = min(p(x), p(y)), which is symmetric. A distribution with balanced flows is stationary.

```python
import numpy as np
rng = np.random.default_rng(0)
log_p = lambda x: np.logaddexp(-0.5 * (x + 2) ** 2, -0.5 * (x - 2) ** 2)   # two humps, unnormalised

def run(step, n=100_000, x=0.0):
    out, accepted = np.empty(n), 0
    for i in range(n):
        y = x + step * rng.normal()
        if np.log(rng.random()) < log_p(y) - log_p(x):
            x, accepted = y, accepted + 1
        out[i] = x
    return out[1000:], accepted / n

for step in (0.2, 3.0, 50.0):
    s, rate = run(step)
    print(f"step {step:5}  accepted {rate:.2f}  mean {s.mean():6.2f}  variance {s.var():.2f}")
```

```output
step   0.2  accepted 0.95  mean   0.20  variance 4.95
step   3.0  accepted 0.55  mean   0.01  variance 5.01
step  50.0  accepted 0.05  mean  -0.02  variance 4.97
```

The true mean is 0 and the variance 5. Tiny steps are nearly always accepted but creep, and may linger on one hump. Huge steps are mostly rejected.

## A walker in the fog

A hiker wants to spend time on each spot in proportion to its height. Step uphill always, downhill sometimes, according to the ratio of heights. Only the local ratio is needed, never the total land.

## Practical points

* Discard the early **burn-in**.
* Successive states are correlated, so n of them are worth fewer independent draws.
* No finite run proves convergence. Run several chains from different starts and compare.

## Relatives

**Gibbs sampling** updates one variable at a time from its conditional. **Hamiltonian** and **Langevin** methods use the gradient of log p to move efficiently; the sampling steps of score-based diffusion models are close kin of the latter.

## Practise

<details><summary>Why does the normalising constant not matter?</summary>
Only ratios of p are used, and it cancels.
</details>

## Key terms

* **MCMC:** sampling through a Markov chain with the target as its long run.
* **Detailed balance:** equal flow in both directions between any two states.
