If a label made no difference, shuffling the labels would not matter. A **permutation test** shuffles them many times and asks how often chance alone gives a difference as large as the real one.

**You need:** [[Bootstrap and Resampling]].

## Run it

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

hard, new, minutes, solved = tickets()
x = np.log(minutes)
observed = x[new].mean() - x[~new].mean()
rng = np.random.default_rng(0)
shuffled = np.empty(10_000)
for i in range(len(shuffled)):
    label = rng.permutation(new)
    shuffled[i] = x[label].mean() - x[~label].mean()
extreme = int(np.sum(np.abs(shuffled) >= abs(observed)))
print(round(float(observed), 3), extreme, round((extreme + 1) / (len(shuffled) + 1), 4))
```

```output
-0.139 163 0.0164
```

The p-value counts the observed arrangement as one of the possibilities, so it is never exactly zero.

## Why it is trustworthy

It assumes only that the labels are **exchangeable** under no effect, which random assignment guarantees. It works for any statistic: medians, ratios, a benchmark score.

## Deal the labels again

If the tool makes no difference, "new" and "old" are stickers that could have landed on any ticket. Re-deal them many times and see how unusual the real deal looks.

## Paired version

When two models answer the same questions, swap their answers within each question at random.

```python
rng = np.random.default_rng(2)
truth = rng.random(500)                       # how easy each question is
model_a = rng.random(500) < truth * 0.90
model_b = rng.random(500) < truth * 0.99
d = model_b.astype(int) - model_a.astype(int)
flips = rng.choice([-1, 1], size=(20_000, 500))
null = (flips * d).mean(axis=1)
print(round(float(d.mean()), 3), round(float(np.mean(np.abs(null) >= abs(d.mean()) - 1e-12)), 4))
```

```output
0.046 0.089
```

## Permutation or bootstrap?

A permutation test asks **whether** there is an effect. The bootstrap says **how large** it might be.

## Practise

<details><summary>Why can you not shuffle rows that come in groups from the same user?</summary>
They are not exchangeable one by one. Shuffle whole users.
</details>

## Key terms

* **Permutation test:** comparing a result with those from shuffled labels.
* **Exchangeable:** the order or labels carry no information under the null.
