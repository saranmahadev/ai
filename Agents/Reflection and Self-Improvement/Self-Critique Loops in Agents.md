The agent reviews its own work and revises it. It helps in some cases and does nothing, or harm, in others.

**You need:** [[Evaluator-Optimizer Loops]].

## The loop

Produce, ask "what is wrong with this?", revise, repeat. The second call sees the work as a finished thing to inspect, which is a different job from writing it, and it can be given a checklist the first call did not have.

## What has been measured

| Study | Finding |
| --- | --- |
| [Self-Refine](https://arxiv.org/abs/2303.17651) (2023) | about 20% average improvement over one attempt across 7 tasks, with the same model writing, criticising and revising |
| [Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798) (2023) | without outside feedback, reasoning often did not improve and sometimes got worse |

Both can be true: polishing style or completeness is easier than finding your own reasoning error. These are results for models of that time.

## Where it works and where it does not

It does well when faults are **visible on reading**: a missing requirement, an unclear sentence, a format not followed. It does poorly when judging correctness needs the same ability that produced the answer. A model that believes a wrong step in a proof will usually believe it again, and, asked to find a problem, may "fix" a step that was right.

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

## Reading the formula

Final accuracy is the right answers kept plus the wrong answers repaired. Starting at 80%, fixing 40% of errors and breaking 5% of correct answers gains four points. Fixing 20% and breaking 15% loses eight, because there are four times as many correct answers to damage as wrong ones to repair.

So measure both rates on your own tasks before adding the loop, and revise only when the critique names a concrete fault.

## Practise

<details><summary>What turns self-critique into something reliable?</summary>
A signal from outside the model: tests, a calculator, a search, a person.
</details>

## Key terms

* **Intrinsic self-correction:** revising with no new information.
