Three distributions cover most counting problems: **Bernoulli** (one yes or no), **binomial** (how many yeses in n tries) and **Poisson** (how many rare events in an interval). Their formulas and averages can all be derived.

**You need:** [[Random Variables]], [[Permutations and Combinations]] and [[Independence]].

## Bernoulli

X is 1 with probability p, else 0. E[X] = p. Since X² = X, Var(X) = p − p² = p(1 − p), largest at p = 1/2.

## Binomial

One particular sequence with k successes has probability pᵏ(1 − p)ⁿ⁻ᵏ, and C(n, k) sequences have k successes:

$$P(X=k) = \binom{n}{k} p^k (1-p)^{n-k}$$

The mean needs no sum over k. X is n independent Bernoulli variables added, so **E[X] = np** and **Var(X) = np(1 − p)**.

```python
from math import comb, exp, factorial

def binomial(k, n, p): return comb(n, k) * p ** k * (1 - p) ** (n - k)

print(binomial(2, 5, 0.5), round(binomial(3, 10, 0.3), 4))
mean = sum(k * binomial(k, 10, 0.3) for k in range(11))
var = sum((k - mean) ** 2 * binomial(k, 10, 0.3) for k in range(11))
print(round(mean, 6), round(var, 6))
```

```output
0.3125 0.2668
3.0 2.1
```

## Poisson, as a limit

Cut a minute into n tiny slots, each with a call with probability λ/n. As n grows the binomial becomes

$$P(X=k) = \frac{\lambda^k e^{-\lambda}}{k!}$$

because C(n, k)/nᵏ tends to 1/k! and (1 − λ/n)ⁿ tends to e^(−λ). Mean and variance are both λ.

```python
for n in (10, 100, 10000):
    print(n, round(binomial(2, n, 2 / n), 5))
print("poisson", round(2 ** 2 * exp(-2) / factorial(2), 5))
```

```output
10 0.30199
100 0.27341
10000 0.2707
poisson 0.27067
```

```bench
id: discrete-dist
title: Bernoulli, binomial and Poisson
fallback: Change the parameters and see how the bars of each distribution move.
```

**Try this**

1. Set the binomial's p to 0.5, then 0.05, and watch the shape lose its symmetry.
2. Compare a binomial with large n and small p with a Poisson of λ = np.

## Which one do I have

One yes/no event is Bernoulli. Count successes in a **fixed** number of tries: binomial. Count events in a stretch of time or space with no fixed number of tries: Poisson.

## Two more

The **geometric** distribution counts tries until the first success, with mean 1/p. The **categorical** distribution is one draw from several classes: what a classifier or a language model outputs.

## Practise

<details><summary>Calls average 2 a minute. How likely is a minute with none?</summary>
e^(−2) ≈ 0.135.
</details>

## Key terms

* **Binomial:** successes in n independent trials.
* **Poisson:** counts of rare independent events.
* **Categorical:** one of several classes.
