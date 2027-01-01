Bayes' rule tells you what to believe after seeing data, and the answer is often impossible to compute. **Variational inference** replaces it with a simpler shape that is easy to compute, and adjusts that shape until it fits as well as it can.

**You need:** [[Evidence Lower Bound]], [[KL Divergence]] and [[Bayes Theorem]].

## The sum nobody can do

Bayes' rule divides by p(x), the probability of the data, which adds up **every** possible explanation. With one unknown, that is an easy sum. With 50 unknowns of 10 values each, it has 10⁵⁰ terms.

There are two ways out. [[Markov Chain Monte Carlo]] wanders among the explanations and collects samples. It gets as close as you like, slowly. Variational inference turns the problem into something computers are very good at: **making a number smaller**.

## Inference as fitting

1. Pick a family of simple distributions q, for example all bell curves.
2. Measure how far q is from the true answer p, by KL(q ‖ p).
3. Adjust q's centre and width to make that smaller.

Step 2 seems to need the p we cannot compute. It does not. The **ELBO** differs from the KL only by a constant, log p(x), and can be computed without it. Raising the ELBO lowers the KL.

## What gets lost: the other peak

Suppose the true belief has two peaks: the lost keys are either at home or in the office. We insist on describing it with **one** bell curve. Which one is chosen?

```python
import numpy as np
z = np.linspace(-8, 8, 3201)
dz = z[1] - z[0]
bell = lambda m, s: np.exp(-(z - m) ** 2 / (2 * s * s)) / (s * np.sqrt(2 * np.pi))
p = 0.5 * bell(-2.5, 0.7) + 0.5 * bell(2.5, 0.7)                  # two peaks, at -2.5 and 2.5

def kl(a, b):
    return float(np.sum(a * (np.log(a + 1e-300) - np.log(b + 1e-300))) * dz)

grid = [(m, s) for m in np.arange(-4, 4.01, 0.25) for s in np.arange(0.3, 4, 0.1)]
for name, distance in (("KL(q || p)", lambda q: kl(q, p)), ("KL(p || q)", lambda q: kl(p, q))):
    m, s = min(grid, key=lambda g: distance(bell(*g)))
    print(f"smallest {name}: centre {m:5.2f}, width {s:.1f}")
```

```output
smallest KL(q || p): centre -2.50, width 0.7
smallest KL(p || q): centre  0.00, width 2.6
```

Variational inference uses the first. It sits neatly on one peak and **forgets the other exists**. (Which one is a matter of where it starts.) It says "the keys are at home", with confidence.

The reason is in the direction of the KL. KL(q ‖ p) punishes q for putting belief where p has none, and the valley between the peaks is such a place. It does not punish q for **missing** something.

The other direction stretches over both peaks and centres on the valley, where the keys certainly are not. Each answer is wrong in its own way, and you should know which one you are getting.

## What gets lost: how things move together

The most common simplification treats every unknown as independent of the others. It is called **mean field**. Take two quantities that are really strongly linked:

```python
S = np.array([[1.0, 0.9], [0.9, 1.0]])                            # both have spread 1, correlation 0.9
print("true spread of each:      ", np.sqrt(np.diag(S)))
print("mean-field spread of each:", (1 / np.sqrt(np.diag(np.linalg.inv(S)))).round(2))
```

```output
true spread of each:       [1. 1.]
mean-field spread of each: [0.44 0.44]
```

(For a Gaussian, the best independent approximation is known exactly, and that is the formula used.) The centres come out right, and the spread is less than half of what it should be. Asked "how sure are you?", it answers with far too much confidence.

**Variational inference tends to be right about the middle and overconfident about the edges.** Remember that sentence when somebody shows you its error bars.

## When to use it

| | Variational inference | Sampling (MCMC) |
| --- | --- | --- |
| Speed | fast, works on huge data sets | slow |
| With more time | stops at the best q in the family | keeps getting closer to the truth |
| Uncertainty | usually too small | reliable, if run long enough |

Use it when the data is large, when you need the centre more than the edges, or inside a model that is being trained, as in the variational autoencoders of [[Deep Learning]]. If a decision rests on the error bars, sample instead, or compare the two on a small case first.

A thorough introduction is the [review by Blei, Kucukelbir and McAuliffe](https://arxiv.org/abs/1601.00670) (2016).

## Practise

<details><summary>Why does raising the ELBO bring q closer to the true posterior, which we cannot compute?</summary>
log p(x) = ELBO + KL(q ‖ posterior), and the left side does not depend on q. So whatever the ELBO gains, the KL loses.
</details>

<details><summary>A mean-field model gives a parameter as 3.0 ± 0.1. What would you suspect?</summary>
That ±0.1 is too narrow, above all if the parameter is linked to others.
</details>

## Key terms

* **Posterior:** the belief after seeing the data.
* **Variational family:** the set of simple distributions allowed as an approximation.
* **Mean field:** approximating the unknowns as independent of each other.
