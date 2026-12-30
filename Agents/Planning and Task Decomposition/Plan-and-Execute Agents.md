Write the **whole plan first**, then carry it out, instead of deciding one step at a time.

**You need:** [[Goal Decomposition into Subtasks]].

## The two shapes

A reactive agent, in the style often called **ReAct** (reason, then act), alternates thinking and acting, so each decision uses everything seen so far. A plan-and-execute agent separates the two: a capable model writes the steps, and cheaper code or models carry them out, returning to the planner only when needed. Plans often refer to earlier results by name ("search for the winner found in step 1"), so that the executor can fill them in without another planning call.

## Two styles, counted

A **reactive** agent calls the expensive model at every step. A **plan-and-execute** agent calls it to plan, then uses cheap execution:

```python
def cost(steps, big=0.02, small=0.002, replans=0):
    reactive = steps * big
    planned = big * (1 + replans) + steps * small
    return reactive, planned

for steps in (2, 5, 20):
    r, p = cost(steps)
    print(f"{steps:2} steps: reactive ${r:.3f}   plan-and-execute ${p:.3f}")
print("20 steps with 6 replans:", "${:.3f}".format(cost(20, replans=6)[1]))
```

```output
 2 steps: reactive $0.040   plan-and-execute $0.024
 5 steps: reactive $0.100   plan-and-execute $0.030
20 steps: reactive $0.400   plan-and-execute $0.060
20 steps with 6 replans: $0.180
```

(Illustrative prices.) A reactive agent also resends a growing history each step, which widens the gap.

```bench
id: plan-execute-calls
title: Calls to the planner
fallback: Change the number of steps and compare model calls.
```

## Reading the costs

With these prices a 20-step task costs $0.40 reactively and $0.06 planned, and remains cheaper at $0.18 even with six re-plans. The saving comes entirely from calling the expensive model less. It disappears if executing a step needs real judgement, because then the "cheap" executor must be as capable as the planner, or if a bad plan sends the run far down the wrong path before anyone looks.

## Trade-off

Planning first is cheaper, can run steps in parallel and lets a person **approve** the plan. But it is blind to what execution will reveal. [Plan-and-Solve](https://arxiv.org/abs/2305.04091) and [ReWOO](https://arxiv.org/abs/2305.18323) study versions of the idea.

## Practise

<details><summary>When is a plan worth showing to a person?</summary>
Before actions that are costly or cannot be undone.
</details>

## Key terms

* **Executor:** the part that carries out planned steps.
