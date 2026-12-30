One **supervisor** agent holds the goal, hands subtasks to specialist agents and combines what they return.

**You need:** [[Routing Between Specialized Prompts]].

![A supervisor delegates to three agents and receives their reports.](_figures/supervisor.svg)

## Why have a supervisor

One agent working on a large task fills its context with every detail of every part. A supervisor keeps only the goal and short reports, while each worker starts with a clean context for one job. Workers can run in parallel and hold different tools.

## What is passed matters

A worker sees only what it is given:

```python
def worker(brief):
    missing = [k for k in ("task", "constraints", "return") if k not in brief]
    if missing:
        return f"guessing, because the brief lacks: {missing}"
    return f"done: {brief['task']} within {brief['constraints']}, returning {brief['return']}"

print(worker({"task": "find hotels in Goa"}))
print(worker({"task": "find hotels in Goa", "constraints": "under 4,000 rupees, 12-14 May", "return": "3 options with links"}))
```

```output
guessing, because the brief lacks: ['constraints', 'return']
done: find hotels in Goa within under 4,000 rupees, 12-14 May, returning 3 options with links
```

A vague delegation is the usual cause of duplicated or useless work.

```bench
id: supervisor-orchestrator-topology
title: Count the channels
fallback: Change the number of agents and compare a supervisor with everyone talking to everyone.
```

The supervisor is also a **bottleneck** and a single point of failure.

## What a good brief contains

The task, why it matters to the whole, the constraints, what to return and in what form, and when to stop. The first call above had only a task, and its worker had to guess dates and budget: two workers guessing differently would produce results that cannot be combined.

Communication also explains the shape. With everyone talking to everyone, n agents have n(n − 1)/2 channels (45 for ten); with a supervisor there are n. The price is that everything passes through one agent, which can drop a detail or become the slowest step.

## Practise

<details><summary>What should a worker return?</summary>
A short result with its sources and what it could not do, not its whole transcript.
</details>

## Key terms

* **Delegation:** handing a self-contained task to another agent.
