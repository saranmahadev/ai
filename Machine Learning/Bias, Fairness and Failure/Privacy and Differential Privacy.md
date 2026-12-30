Data about people can leak through published tables, statistics and trained models. **Differential privacy** is a precise promise about how much.

**You need:** [[Bias in Data]] and [[Discrete Distributions]].

## Removing names is not enough

Latanya Sweeney estimated that ZIP code, birth date and sex identify most of the US population uniquely, and showed it by finding the Massachusetts governor's medical record. Narayanan and Shmatikov ([2008](https://doi.org/10.1109/SP.2008.33)) re-identified users in an "anonymised" Netflix release.

Averages leak too.

```python
import numpy as np
salaries = np.array([52, 48, 61, 55, 90])
print(salaries.sum() - salaries[:4].sum())       # two totals reveal one person
```

```output
90
```

## How an average leaks

If you know the average salary of ten people, and then of nine after one leaves, simple subtraction gives the leaver's salary. Privacy must hold against combining answers, not only against reading one.

## The definition

A mechanism M is **ε-differentially private** if, for any two datasets differing in one person and any set of outputs S,

$$P(M(D) \in S) \le e^{\varepsilon}\, P(M(D') \in S)$$

(Dwork, McSherry, Nissim and Smith, 2006). Whatever anyone concludes, they could nearly as well have concluded it without your data. Smaller ε, stronger privacy.

## The Laplace mechanism

For a count, one person changes the answer by at most 1. Add Laplace noise of scale 1/ε.

```python
rng = np.random.default_rng(0)
true = 1000
for eps in (0.01, 0.1, 1.0):
    noisy = true + rng.laplace(0, 1 / eps, 100_000)
    print(f"epsilon {eps:4}: typical error {np.mean(np.abs(noisy - true)):6.1f}")
```

```output
epsilon 0.01: typical error   99.8
epsilon  0.1: typical error   10.0
epsilon  1.0: typical error    1.0
```

Privacy costs accuracy. Repeated queries add up: the **privacy budget** is spent.

## Reading the errors

At ε = 1 the count is off by about 1, at 0.1 by 10, at 0.01 by 100. For a count of a million, 100 hardly matters; for a count of 50 it destroys the answer. Privacy is cheap for large groups and expensive for small ones.

## Models remember

A **membership inference** attack guesses whether a record was in the training set, often from the model's higher confidence on it (Shokri and others, [2017](https://arxiv.org/abs/1610.05820)). Large language models can reproduce training text.

**DP-SGD** (Abadi and others, [2016](https://arxiv.org/abs/1607.00133)) clips each example's gradient and adds noise, bounding any one person's influence, at some cost in accuracy.

## Practical care

Collect less, keep it shorter, restrict access. **Federated learning** keeps data on devices, but the updates can still leak, so it is often combined with the above.

## Practise

<details><summary>Does differential privacy stop the model learning that smoking causes harm?</summary>
No. It limits what depends on any single person, not facts about the population.
</details>

## Key terms

* **Sensitivity:** the most one person can change a result.
* **Privacy budget:** the total ε spent.
