The agent reviews its own work and revises it. It helps in some cases and does nothing, or harm, in others.

**You need:** [[Evaluator-Optimizer Loops]].

## What has been measured

| Study | Finding |
| --- | --- |
| [Self-Refine](https://arxiv.org/abs/2303.17651) (2023) | about 20% average improvement over one attempt across 7 tasks, with the same model writing, criticising and revising |
| [Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798) (2023) | without outside feedback, reasoning often did not improve and sometimes got worse |

Both can be true: polishing style or completeness is easier than finding your own reasoning error. These are results for models of that time.

## Why critique alone can hurt

```python
def after_critique(accuracy, fix_wrong, break_right):
    return accuracy * (1 - break_right) + (1 - accuracy) * fix_wrong

for fix, brk in ((0.4, 0.05), (0.2, 0.15)):
    print(f"fixes {fix:.0%} of wrong, breaks {brk:.0%} of right: 80% becomes {after_critique(0.8, fix, brk):.0%}")
```

```output
fixes 40% of wrong, breaks 5% of right: 80% becomes 84%
fixes 20% of wrong, breaks 15% of right: 80% becomes 72%
```

A strong first answer has more to lose than to gain.

```bench
id: self-critique-loop
title: Critique and revise
fallback: Step through rounds of self-critique.
```

## Practise

<details><summary>What turns self-critique into something reliable?</summary>
A signal from outside the model: tests, a calculator, a search, a person.
</details>

## Key terms

* **Intrinsic self-correction:** revising with no new information.
