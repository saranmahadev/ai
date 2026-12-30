A **hypothesis test** asks whether data this extreme would be surprising if there were no effect. The **p-value** is that probability, and it is widely misread.

**You need:** [[Central Limit Theorem]], [[Continuous Distributions]] and [[Conditional Probability]].

## The procedure

1. State the **null hypothesis**: for example, the new tool does not change solve rates.
2. Choose, **before looking**, a statistic and a threshold α.
3. Work out how the statistic behaves if the null is true.
4. The p-value is the chance of a result at least as extreme as yours.

```bench
id: null-distribution
title: Simulate the null world
fallback: Simulate many experiments with no effect and see how often chance produces a result as large as yours.
```

## On the tickets

```python
import numpy as np

def tickets(n=400, seed=7, randomised=True):
    rng = np.random.default_rng(seed)
    hard = rng.random(n) < 0.3
    chance_new = 0.5 if randomised else np.where(hard, 0.2, 0.8)
    new = rng.random(n) < chance_new
    minutes = np.exp(rng.normal(np.log(20) + 0.7 * hard - 0.15 * new, 0.5))
    solved = rng.random(n) < 0.70 - 0.25 * hard + 0.05 * new
    return hard, new, minutes, solved

from math import erfc, sqrt
hard, new, minutes, solved = tickets()
k1, n1, k0, n0 = int(solved[new].sum()), int(new.sum()), int(solved[~new].sum()), int((~new).sum())
p = (k1 + k0) / (n1 + n0)
z = (k1 / n1 - k0 / n0) / sqrt(p * (1 - p) * (1 / n1 + 1 / n0))
print(round(k1 / n1, 3), round(k0 / n0, 3), " z =", round(z, 2), " p =", round(erfc(abs(z) / sqrt(2)), 3))
```

```output
0.671 0.642  z = 0.61  p = 0.541
```

## The same p-value without a formula

Build the null world directly: keep the outcomes, deal the "new tool" labels out at random many times, and see how often chance alone gives a gap as large as the real one.

```python
r = np.random.default_rng(0)
observed = k1 / n1 - k0 / n0
labels, extreme = new.copy(), 0
for _ in range(10_000):
    r.shuffle(labels)                                     # if the tool does nothing, the labels are arbitrary
    gap = solved[labels].mean() - solved[~labels].mean()
    extreme += abs(gap) >= abs(observed) - 1e-12
print(f"observed gap {observed:.3f}; a gap at least this big in {extreme / 10_000:.3f} of shuffles")
```

```output
observed gap 0.029; a gap at least this big in 0.597 of shuffles
```

This is a **permutation test**. It gives much the same answer as the formula (0.60 against 0.54, both nowhere near surprising), and it makes the definition concrete: a p-value is the share of no-effect worlds that look at least as surprising as yours.

## The courtroom

The null hypothesis is presumed until the evidence would be surprising under it. "Not guilty" is not "proven innocent": a large p-value says only that the data did not surprise.

## Reading p correctly

A p-value is **P(data this extreme | no effect)**. It is not the chance that there is no effect, not the chance the result is a fluke, and not the size of the effect. The American Statistical Association said as much in a formal statement in 2016.

## Two ways to be wrong

| | Effect is absent | Effect is present |
| --- | --- | --- |
| You reject the null | false positive (rate α) | correct (**power**) |
| You do not | correct | false negative (β) |

A large p-value can simply mean too little data: see [[Power and Sample Size]].

## Looking many times

```python
r = np.random.default_rng(0)
a = r.binomial(200, 0.65, (2000, 20))                    # 2,000 studies, 20 comparisons each, no effect anywhere
b = r.binomial(200, 0.65, (2000, 20))
pooled = (a + b) / 400
z_all = (a - b) / 200 / np.sqrt(pooled * (1 - pooled) * 2 / 200)
for name, limit in (("0.05 for each", 1.96), ("0.05 / 20 for each", 3.023)):
    print(f"{name:19} share of studies with at least one 'discovery': {np.mean((np.abs(z_all) > limit).any(axis=1)):.2f}")
```

```output
0.05 for each       share of studies with at least one 'discovery': 0.64
0.05 / 20 for each  share of studies with at least one 'discovery': 0.05
```

With no real effect at all, testing 20 things at 0.05 finds "something" in most studies. Dividing the threshold by the number of tests (**Bonferroni**) restores the promise, at the price of missing more real effects. The same trap appears when a study is checked every day and stopped as soon as p dips below 0.05, or when only the best of many models is reported.

## Statistical is not practical

With a million tickets a difference of a few seconds is "significant". Report the effect and its interval.

Which test fits which data: [[Choosing a Statistical Test]].

## Practise

<details><summary>p = 0.03. Is there a 97% chance the effect is real?</summary>
No. That would need the prior chance of an effect.
</details>

## Key terms

* **Null hypothesis:** the assumption of no effect.
* **p-value:** probability, under the null, of a result at least as extreme.
* **Power:** chance of detecting an effect that exists.
