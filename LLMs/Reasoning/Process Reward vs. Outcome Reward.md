Should training score only the **final answer**, or **every step**?

**You need:** [[Chain-of-Thought Prompting]] and [[Reward Modeling]].

## What each can teach

An outcome reward says a chain ended well. A process reward says **which step** went wrong, a much sharper signal for learning, if you can get it.

## Right answer, wrong work

```python
steps = [("start with 3 apples, buy 4", 3 + 4, 7),
         ("eat 2", 7 - 2, 4),                    # slip: should be 5
         ("receive 3", 4 + 3, 8)]                # second slip cancels the first
print("outcome reward:", int(steps[-1][2] == 8))
print("process reward:", [int(claimed == true) for _, true, claimed in steps])
```

```output
outcome reward: 1
process reward: [1, 0, 0]
```

```bench
id: process-vs-outcome-reward
title: Score the answer or the steps
fallback: Compare rewards for solutions with correct answers and flawed steps.
```

## Reading the example

The final answer is right, so the outcome reward is 1, and training would reinforce all of this working, including the two wrong steps that happened to cancel. The process reward marks only the first step correct. Models trained on outcomes alone can learn habits that succeed by luck on the training problems and fail on new ones.

## Trade-off

| | Outcome | Process |
| --- | --- | --- |
| Labels | cheap, often automatic | expensive, step by step |
| Catches lucky guesses | no | yes |
| Can be gamed | by shortcuts to the answer | by plausible-looking steps |

[Lightman and others (2023)](https://arxiv.org/abs/2305.20050) released hundreds of thousands of step labels and found a process reward model picked correct solutions more reliably. Later systems often rely on outcome rewards because they scale.

## Practise

<details><summary>Can a process score be automated?</summary>
Sometimes: each line of a formal proof or a unit-tested step can be checked.
</details>

## Key terms

* **Process reward:** a score for each reasoning step.
