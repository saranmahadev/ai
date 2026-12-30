Two things can move together because one causes the other, because the other causes the one, because something else causes both, because of how the data was selected, or by chance.

**You need:** [[Covariance and Correlation]] and [[Independence]].

## A reversal

The company rolled the tool out informally: staff used it mostly on **easy** tickets.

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

hard, new, minutes, solved = tickets(n=4000, randomised=False)
print("overall   old", round(float(solved[~new].mean()), 3), " new", round(float(solved[new].mean()), 3))
for name, m in (("easy", ~hard), ("hard", hard)):
    print(name, "     old", round(float(solved[m & ~new].mean()), 3), " new", round(float(solved[m & new].mean()), 3),
          " share given new tool", round(float(new[m].mean()), 2))
```

```output
overall   old 0.531  new 0.72
easy      old 0.701  new 0.749  share given new tool 0.8
hard      old 0.433  new 0.459  share given new tool 0.2
```

Overall the new tool looks far better than the 5 points it truly adds: it was handed the easier work. With the split reversed, a helpful tool could even look harmful. A trend that reverses or changes sharply when data is grouped is **Simpson's paradox**.

## Reading the reversal

Within easy tickets the new tool adds about 5 points, and within hard ones about 3. Overall it seems to add 19, because the new tool was used on 80% of easy tickets and 20% of hard ones.

## The hidden third thing

![Difficulty points to both use of the new tool and whether the ticket is solved; the tool also points to solved.](_figures/confounder.svg)

Difficulty is a **confounder**: it affects both the choice and the result.

## Other routes to correlation

* **Reverse cause:** firefighters are seen where fires are large.
* **Selection:** among admitted students, two helpful traits can appear to oppose each other, because lacking both kept people out.
* **Chance:** search enough pairs and some will match.

## What settles it

Change one thing yourself and leave the rest to chance. That is a **randomised experiment** (an A/B test). Where that is impossible, [[Causal Inference Basics]] shows what can be done and what must be assumed.

## In AI

A classifier that learns "snow means wolf" from its photos fails on a dog in snow. Prediction needs only correlation; deciding what to **do** needs causes.

## Practise

<details><summary>Towns with more libraries have more crime. Likely reason?</summary>
Population: bigger towns have more of both.
</details>

## Key terms

* **Confounder:** a cause of both the supposed cause and the effect.
* **Simpson's paradox:** a trend that reverses when groups are combined.
