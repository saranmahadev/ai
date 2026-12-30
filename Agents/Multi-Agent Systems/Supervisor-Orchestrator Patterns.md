One **supervisor** agent holds the goal, hands subtasks to specialist agents and combines what they return.

**You need:** [[Routing Between Specialized Prompts]].

![A supervisor delegates to three agents and receives their reports.](_figures/supervisor.svg)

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

## Practise

<details><summary>What should a worker return?</summary>
A short result with its sources and what it could not do, not its whole transcript.
</details>

## Key terms

* **Delegation:** handing a self-contained task to another agent.
