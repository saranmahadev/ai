We study a **sample** to learn about a **population**. Chance error shrinks as the sample grows. **Bias**, from how the sample was chosen, does not.

**You need:** [[Law of Large Numbers]], [[Central Limit Theorem]] and [[Describing Data]].

## Chance error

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

hard, new, minutes, solved = tickets(n=200_000, seed=1)
truth = np.median(minutes)
rng = np.random.default_rng(0)
for n in (25, 100, 1600):
    medians = np.array([np.median(rng.choice(minutes, n)) for _ in range(2000)])
    print(f"n={n:5}  average {medians.mean():5.1f}  spread {medians.std():.2f}  (truth {truth:.1f})")
```

```output
n=   25  average  22.7  spread 3.54  (truth 22.5)
n=  100  average  22.5  spread 1.67  (truth 22.5)
n= 1600  average  22.5  spread 0.42  (truth 22.5)
```

## Bias

Suppose we only sample tickets that customers rated, and people rate quick ones more often.

```python
weight = 1 / minutes
weight /= weight.sum()
for n in (100, 10_000):
    s = rng.choice(minutes, n, p=weight)
    print(n, round(float(np.median(s)), 1))
```

```output
100 15.6
10000 15.9
```

A hundred times more data gives a more precise wrong answer. In 1936 the *Literary Digest* received over two million poll replies and predicted the wrong winner of the US presidential election.

## The soup spoon

A spoonful tells you about a pot of soup if the soup is stirred. A bigger spoon from the top of an unstirred pot only tells you more precisely about the top.

## Kinds of bias

| Name | What happens |
| --- | --- |
| selection | some members are likelier to be picked |
| non-response | those who answer differ from those who do not |
| survivorship | only what lasted is seen |
| measurement | the instrument or question distorts |

## Ways to sample

**Simple random:** everyone equally likely. **Stratified:** sample within groups, so that rare ones appear. **Cluster:** sample whole groups; cheaper, with more error than the count suggests.

## In AI

A model learns the population its data came from. A face dataset or a corpus of text that leaves people out yields a model that works worse for them.

## Practise

<details><summary>Why can a random sample of 1,000 describe a country?</summary>
The error depends mainly on the sample size, not on the population size.
</details>

## Key terms

* **Sampling bias:** systematic error from how the data was chosen.
* **Stratified sample:** random within each group.
