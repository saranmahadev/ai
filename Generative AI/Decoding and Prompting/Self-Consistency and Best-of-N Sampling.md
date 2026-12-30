Sample **several** answers, then vote or pick the best. It trades computation for reliability.

**You need:** [[Temperature and Nucleus (Top-p) Sampling]].

## Majority voting

If each independent attempt is right with probability p and wrong answers split between two others:

```python
import numpy as np
rng = np.random.default_rng(0)

def vote_accuracy(p, n, trials=20000):
    answers = rng.choice(3, size=(trials, n), p=[p, (1 - p) / 2, (1 - p) / 2])   # 0 is correct
    counts = np.stack([(answers == k).sum(1) for k in range(3)], 1)
    counts = counts + rng.random(counts.shape) * 0.5                             # break ties at random
    return np.mean(counts.argmax(1) == 0)

for p in (0.6, 0.4, 0.3):
    print(f"single {p:.1f}:  " + "   ".join(f"{n} samples {vote_accuracy(p, n):.2f}" for n in (1, 5, 21)))
```

```output
single 0.6:  1 samples 0.60   5 samples 0.77   21 samples 0.97
single 0.4:  1 samples 0.40   5 samples 0.45   21 samples 0.57
single 0.3:  1 samples 0.30   5 samples 0.28   21 samples 0.23
```

Voting helps when the right answer is the **most common** one, even below 50%. When it is not, voting makes things worse. And real samples from one model share mistakes, so the gain is smaller than independence suggests.

```bench
id: self-consistency-vote
title: Take a vote
fallback: Change the accuracy of one attempt and the number of samples.
```

## Best-of-N

Where answers cannot be matched for voting (essays, programs), score each and keep the best: run the tests, check the format, or use a reward model. The result is only as good as the checker.

Self-consistency over reasoning chains was studied by [Wang and others (2022)](https://arxiv.org/abs/2203.11171).

## Practise

<details><summary>What does this cost?</summary>
About N times the generated tokens, in money and, unless run in parallel, in time.
</details>

## Key terms

* **Self-consistency:** choosing the answer most sampled reasoning paths agree on.
