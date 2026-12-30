A simpler route: generate several answers, keep the best-scored one, and **fine-tune on the winners**.

**You need:** [[Reward Modeling]] and [[Self-Consistency and Best-of-N Sampling]].

## Two uses of the same idea

Best-of-N at **answering** time generates N replies and returns the best one, paying N times for every request. Using the winners as **training data** pays that cost once, and the tuned model then produces something like them in a single attempt.

## How much does choosing help?

```python
import numpy as np
rng = np.random.default_rng(0)
for n in (1, 4, 16, 64):
    best = rng.normal(size=(100_000, n)).max(1)          # reward scores of n answers
    print(f"best of {n:2}: average score {best.mean():5.2f}")
```

```output
best of  1: average score -0.00
best of  4: average score  1.03
best of 16: average score  1.76
best of 64: average score  2.34
```

Each quadrupling adds less than the one before.

## Then learn from them

Ordinary SFT on the selected answers moves the model towards them, and the cycle can repeat. It is stable and easy, at the price of generating many answers that are thrown away. Llama 2 used it alongside PPO ([Touvron and others, 2023](https://arxiv.org/abs/2307.09288)).

## Reading the gains

Going from 1 to 4 samples adds about 1.03, from 4 to 16 about 0.73, from 16 to 64 about 0.58: each fourfold increase in cost buys less. A second limit: you can only pick from what the model can already produce. If no sample solves the problem, choosing among them does not help.

## The same risk

Selecting hard for a flawed score selects for its flaws ([[Reward Hacking and Sycophancy]]).

## Practise

<details><summary>Why can best-of-N be used without any training?</summary>
Do the selection when answering: generate N and return the top one.
</details>

## Key terms

* **Rejection sampling:** keeping only samples that pass a test.
