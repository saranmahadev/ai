Draft, criticise, revise. Whether this helps depends on **where the criticism comes from**.

**You need:** [[Tree-of-Thought and Search-Based Reasoning]].

## The question to ask first

Before adding a revision loop, ask what the critic knows that the author did not. A test run knows whether the code works. The same model asked to look again mostly knows what it knew before.

## With a real check and without one

A solver that is right 60% of the time gets three chances to revise:

```python
import random
random.seed(0)

def run(detect, false_alarm, rounds=3, p=0.6, trials=100_000):
    right = 0
    for _ in range(trials):
        ok = random.random() < p
        for _ in range(rounds):
            flagged = random.random() < (false_alarm if ok else detect)
            if flagged:
                ok = random.random() < p                  # rewrite from scratch
        right += ok
    return right / trials

print(f"no revision:            {run(0, 0, rounds=0):.0%}")
print(f"tests as critic:        {run(detect=1.0, false_alarm=0.0):.0%}")
print(f"decent self-critic:     {run(detect=0.6, false_alarm=0.2):.0%}")
print(f"guessing self-critic:   {run(detect=0.3, false_alarm=0.3):.0%}")
```

```output
no revision:            60%
tests as critic:        97%
decent self-critic:     78%
guessing self-critic:   60%
```

A critic that cannot tell right from wrong adds cost and nothing else.

```bench
id: self-refine-rounds
title: Rounds of revision
fallback: Change the critic's reliability and watch accuracy across rounds.
```

## Reading the four lines

With tests, three revisions take 60% to 97%. A fairly good self-critic reaches 78%. A critic that guesses leaves it at 60%: it rejects right and wrong answers alike, so nothing improves and three times the compute is spent. These are simulations with chosen error rates; measure your own critic's.

## What studies found

[Self-Refine](https://arxiv.org/abs/2303.17651) improved writing and code with self-feedback. For reasoning, [Huang and others (2023)](https://arxiv.org/abs/2310.01798) found that without external feedback, models often failed to fix errors and sometimes broke correct answers. Give the model **something external**: tests, a calculator, search results.

## Practise

<details><summary>Why is revising code easier than revising a history answer?</summary>
Code can be run; the error message is external evidence.
</details>

## Key terms

* **External feedback:** information from outside the model.
