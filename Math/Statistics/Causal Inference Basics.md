**Causal inference** asks what would happen if we **changed** something. The data alone cannot answer it: you also need a design or stated assumptions.

**You need:** [[Correlation vs Causation]] and [[Confidence Intervals]].

## The missing half

Each ticket has two **potential outcomes**: with the tool and without. We see one. The effect is the difference, and for a single ticket it is never observed. We estimate the **average** effect (Neyman's and Rubin's framework).

## Randomisation

If chance decides who gets the tool, the two groups are alike on average in everything, measured or not, so their difference estimates the effect.

## Adjusting when you could not randomise

If you know what drove the choice, compare like with like, then average over the population (**stratification**).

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

hard, new, minutes, solved = tickets(n=20_000, randomised=False)

naive = solved[new].mean() - solved[~new].mean()
adjusted = sum((solved[s & new].mean() - solved[s & ~new].mean()) * s.mean() for s in (hard, ~hard))
print("naive", round(float(naive), 3), " adjusted", round(float(adjusted), 3), " truth 0.05")
```

```output
naive 0.188  adjusted 0.052  truth 0.05
```

## Reading the estimates

The naive difference is 0.188; comparing within difficulty gives 0.052 and so does weighting, against a truth of 0.05. Adjustment worked **because** difficulty was the only confounder and it was recorded.

## Weighting

**Inverse propensity weighting**: weight each ticket by 1 over the chance it had of getting what it got. Rare cases count more, rebuilding a balanced population.

```python
propensity = np.where(hard, new[hard].mean(), new[~hard].mean())
treated = np.sum(solved * new / propensity) / np.sum(new / propensity)
control = np.sum(solved * ~new / (1 - propensity)) / np.sum(~new / (1 - propensity))
print(round(float(treated - control), 3))
```

```output
0.052
```

## The assumptions

* **No unmeasured confounding:** everything that drives both choice and outcome is in the data. It cannot be tested.
* **Overlap:** every kind of case has some chance of either treatment.
* **No interference:** one case's treatment does not change another's outcome.

## Do not adjust for everything

Draw the causes as a graph (Judea Pearl's approach).

![Three small graphs: a confounder pointing to both treatment and outcome, to be adjusted; a mediator between treatment and outcome, not to be adjusted; a collider pointed to by both, not to be adjusted.](_figures/graphs.svg)

A **mediator** carries the effect: adjusting removes it. A **collider** is caused by both: adjusting creates a false link.

```python
rng = np.random.default_rng(0)
talent, luck = rng.normal(size=100_000), rng.normal(size=100_000)    # unrelated
chosen = talent + luck > 1.5                                        # a collider
print(round(float(np.corrcoef(talent, luck)[0, 1]), 3), round(float(np.corrcoef(talent[chosen], luck[chosen])[0, 1]), 3))
```

```output
0.002 -0.676
```

## When there is no overlap or a hidden cause

**Difference-in-differences** compares changes over time between a group that got the change and one that did not. **Instrumental variables** use something that nudges treatment and affects the outcome only through it. **Regression discontinuity** compares cases just above and below a cut-off.

## Practise

<details><summary>Should you adjust for customer satisfaction when estimating the tool's effect on repeat purchases?</summary>
No if the tool changes satisfaction, which then affects purchases: it is a mediator.
</details>

## Key terms

* **Potential outcomes:** what would happen under each choice.
* **Propensity:** the chance of receiving the treatment.
* **Collider:** a common effect of two variables.
