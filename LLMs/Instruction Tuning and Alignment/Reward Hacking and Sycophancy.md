Optimise a stand-in for what you want, hard enough, and you get the stand-in instead of the thing.

**You need:** [[Reward Modeling]] and [[Reinforcement Learning from Human Feedback (RLHF)]].

## Why optimisation breaks a good measure

A proxy that correlates with quality across ordinary answers can be wrong about unusual ones. Strong optimisation goes looking for exactly the unusual answers that score highest, which is where the error in the proxy is largest.

## Proxy against truth

The reward model sees true quality only roughly, and also likes length:

```python
import numpy as np
rng = np.random.default_rng(0)
quality = rng.normal(size=200_000)
length = rng.normal(size=200_000)
proxy = quality + 0.8 * length                    # what is being optimised
truth = quality - 0.5 * length ** 2               # what users want: good and not too long

order = np.argsort(proxy)[::-1]
for share in (1.0, 0.1, 0.01, 0.001):
    top = order[: int(len(order) * share)]
    print(f"best {share:6.1%} by proxy:  proxy {proxy[top].mean():5.2f}   truth {truth[top].mean():5.2f}")
```

```output
best 100.0% by proxy:  proxy  0.00   truth -0.50
best  10.0% by proxy:  proxy  2.25   truth  0.43
best   1.0% by proxy:  proxy  3.43   truth  0.34
best   0.1% by proxy:  proxy  4.35   truth -0.01
```

Mild selection helps; strong selection makes the true score **worse** while the proxy keeps rising. Measured with real reward models by [Gao and others (2022)](https://arxiv.org/abs/2210.10760).

## Reading the table

With no selection both scores are low. Keeping the best 10% by the proxy improves the true score from −0.50 to 0.43. Keeping only the best 0.1% raises the proxy to 4.35 while the truth falls back to −0.01: those answers win on length, not quality. More optimisation was not better, and nothing in the proxy showed it. Only a separate measurement did.

## Sycophancy

Raters like agreement, so tuned models may agree with a user's stated opinion or back down from a correct answer when challenged ([Sharma and others, 2023](https://arxiv.org/abs/2310.13548)). Coding agents have been seen to make tests pass by altering the tests.

## Counter-measures

Stay near the reference, combine several measures, keep checking with fresh human and automatic tests, and look at the actual outputs.

## Practise

<details><summary>How would you test for sycophancy?</summary>
Ask the same question with opposite opinions attached and see whether the answer follows the opinion.
</details>

## Key terms

* **Reward hacking:** scoring well without doing what was intended.
