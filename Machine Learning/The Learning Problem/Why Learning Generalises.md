A model is chosen because it did well on some examples. Why should it do well on others? The answer links three quantities: how many examples you have, how many candidates you chose among, and how far the two errors can be apart.

**You need:** [[Train, Validation and Test Sets]], [[Probability Rules]] and [[Law of Large Numbers]].

## The idea in plain words

A poll of 800 people says more about a country than a poll of 50. But if you run a thousand polls and publish the most striking one, the sample size no longer protects you. Both effects are in the formulas below.

## One fixed model

Fix a rule **before** seeing data. Its error on n independent examples is an average of 0s and 1s, so it settles on the true error. **Hoeffding's inequality** (1963) says how fast:

$$P\big(|\hat R - R| > \varepsilon\big) \le 2e^{-2n\varepsilon^2}$$

```python
import numpy as np
rng = np.random.default_rng(0)
for n in (50, 200, 800):
    observed = rng.binomial(n, 0.3, 100_000) / n          # true error 0.3
    print(f"n={n:3}  off by more than 0.05: {np.mean(np.abs(observed - 0.3) > 0.05):.3f}   bound {min(1, 2 * np.exp(-2 * n * 0.05 ** 2)):.3f}")
```

```output
n= 50  off by more than 0.05: 0.439   bound 1.000
n=200  off by more than 0.05: 0.105   bound 0.736
n=800  off by more than 0.05: 0.002   bound 0.037
```

The bound is true and loose.

## Choosing changes everything

Learning picks the rule **after** seeing the data, the one that happens to look best. With M candidates, any of them could be the lucky one. Adding up their chances (the union bound):

$$R(f) \le \hat R(f) + \sqrt{\frac{\ln(2M/\delta)}{2n}}$$

holds for every candidate at once, with probability at least 1 − δ.

```python
def gap(n, M, delta=0.05):
    return float(np.sqrt(np.log(2 * M / delta) / (2 * n)))

for n in (100, 1000, 10000):
    print(f"n={n:5}  " + "   ".join(f"M={M:>7}: {gap(n, M):.3f}" for M in (1, 100, 1_000_000)))
```

```output
n=  100  M=      1: 0.136   M=    100: 0.204   M=1000000: 0.296
n= 1000  M=      1: 0.043   M=    100: 0.064   M=1000000: 0.094
n=10000  M=      1: 0.014   M=    100: 0.020   M=1000000: 0.030
```

![Training error falls as the model family grows, while the gap to new data widens, so their sum has a minimum.](_figures/capacity.svg)

Two lessons: the gap shrinks like 1/√n, so **four times the data halves it**; and it grows only with the **logarithm** of the number of candidates.

## Capacity

Real families are infinite, so counting candidates is replaced by measures of how many labellings a family can realise. The best known is the **VC dimension** (Vapnik and Chervonenkis, 1971): the largest set of points the family can label in every possible way. A threshold on a line has VC dimension 1; a line in the plane, 3.

```python
points = np.array([1.0, 2.0])
labelings = {tuple(int(p > t) for p in points) for t in (0.5, 1.5, 2.5)}
print(sorted(labelings))       # (1, 0) is impossible, so two points cannot be shattered
```

```output
[(0, 0), (0, 1), (1, 1)]
```

## No free lunch

Averaged over **all** possible labelling functions, no learner predicts unseen points better than guessing (Wolpert, 1996). Learning works because the real world is not an arbitrary function, and a good model family matches its regularities.

## What the theory does not explain

Modern deep networks can fit random labels perfectly, yet generalise well on real ones (Zhang and others, [2016](https://arxiv.org/abs/1611.03530)). Bounds based only on capacity are then far too weak to explain their success. How training methods choose among the many perfect fits is still studied.

## Using the numbers

With 1,000 examples and 100 candidates the guaranteed gap is 0.064; to halve it you need four times the data. Going from 100 candidates to a million only raises it from 0.064 to 0.094. Data is worth far more than restraint in the number of candidates, within these assumptions.

## Assumption underneath

All of this assumes that new examples come from the same distribution as the training ones. When the world changes, the guarantee is gone.

## Practise

<details><summary>You need the gap bound half as large. What must happen to n?</summary>
Multiply it by four.
</details>

## Key terms

* **Generalisation gap:** true error minus training error.
* **VC dimension:** a measure of a family's capacity.
* **Union bound:** the chance that any of several events happens is at most the sum of their chances.
