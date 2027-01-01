A ranking compresses many numbers into one order, and the order depends on choices someone made.

**You need:** [[Capability Evaluation vs. Safety Evaluation]].

## Scores are samples

A benchmark is a sample of possible questions. Another sample of the same kind would give a somewhat different score, and the ± shows how different.

## Is the gap real?

```python
from math import sqrt
for name, p, n in (("model A", 0.861, 500), ("model B", 0.848, 500), ("model A", 0.861, 14000), ("model B", 0.848, 14000)):
    half = 1.96 * sqrt(p * (1 - p) / n)
    print(f"{name} on {n:5} questions: {p:.1%} ± {half:.1%}")
```

```output
model A on   500 questions: 86.1% ± 3.0%
model B on   500 questions: 84.8% ± 3.1%
model A on 14000 questions: 86.1% ± 0.6%
model B on 14000 questions: 84.8% ± 0.6%
```

On 500 questions the two cannot be told apart.

## Reading the intervals

On 500 questions the ranges 86.1 ± 3.0 and 84.8 ± 3.1 overlap widely. On 14,000 the ranges are ± 0.6 and separate. The gap is the same 1.3 points; only the evidence changed. These intervals cover sampling of questions, not differences in prompting or settings, which can easily move a score by more than that.

## Weights change winners

A single score is an average of several tests, and somebody chose how much each one counts. Double the weight of coding and another model may come first, although no model has changed. Before you use a ranking, find out what went into it and how close that is to your work.

```bench
id: leaderboard-reweight
title: Change the weights
fallback: Reweight the categories and watch the ranking change.
```

## Human-vote rankings

[Chatbot Arena](https://arxiv.org/abs/2403.04132) ranks models from users' blind pairwise votes. It reflects real prompts, but also taste for style and length, and who is voting. [Singh and others (2025)](https://arxiv.org/abs/2504.20879) argued that private testing and unequal access to data let some providers climb.

**Goodhart:** once a ranking matters, people optimise for the ranking.

Use leaderboards to **shortlist**, then test on your own task ([[Building Your Own Eval Set]]).

## Practise

<details><summary>Model X tops a coding leaderboard. What should you still check?</summary>
Your language and code base, cost, latency, licence and failure behaviour.
</details>

## Key terms

* **Leaderboard:** a public ranking of models by a chosen measure.
