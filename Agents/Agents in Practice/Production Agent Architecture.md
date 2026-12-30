Around the loop, a production agent needs a queue, saved state, permissions, limits, traces and a way to stop.

**You need:** [[Anatomy of an Agent Architecture]] and [[Observability and Tracing for Agent Runs]].

![A request is queued, the agent loop calls a model and gated tools, and state and traces are stored.](_figures/production.svg)

## What changes outside the notebook

A demo runs once, for one person, to completion. A service runs thousands of tasks, some for hours, while machines restart, APIs fail, users cancel and new versions are deployed. The loop stays the same; everything around it is ordinary, careful engineering.

## Survive a crash

Long runs get interrupted. Save after every step and **do not repeat actions**:

```python
done = {}                                     # stands for durable storage
sent = []
def run(steps, crash_after=None):
    for i, step in enumerate(steps, 1):
        if step in done:
            continue
        sent.append(step)                     # the side effect
        done[step] = True                     # checkpoint
        if i == crash_after:
            return "crashed"
    return "finished"

steps = ["charge card", "send receipt", "update stock"]
print(run(steps, crash_after=1), run(steps), sent)
```

```output
crashed finished ['charge card', 'send receipt', 'update stock']
```

The card was charged once. A crash **between** the action and the checkpoint would still repeat it, which is why actions also need idempotency keys ([[Handling Tool Errors and Retries]]).

```bench
id: agent-loop-latency
title: Where the time goes
fallback: Change steps and per-step time and see the total.
```

## Reading the recovery

The first run charged the card, saved that fact and crashed. The second run skipped the completed step and did the other two. Without the checkpoint the card would have been charged twice.

Save the **result** of each step too, not only that it happened, since later steps may need it. And version your saved state: a run started under the old code may resume under the new.

## Also

Step, time and cost limits; approvals that can wait for hours; versioned releases with your [[Build a Task Suite|task suite]] run before each; gradual rollout; a kill switch.

## Practise

<details><summary>An approval takes a day. What should the agent do?</summary>
Save its state and stop, then resume when answered, not hold a process open.
</details>

## Key terms

* **Durable execution:** work that survives restarts.
