No boss: agents coordinate through messages or a shared board, each picking up work it can do.

**You need:** [[Supervisor-Orchestrator Patterns|Supervisor/Orchestrator Patterns]].

## A shared task board

Two agents must not take the same job:

```python
board = {"t1": None, "t2": None, "t3": None}
def claim(agent, task):
    if board[task] is None:          # in a real system this must be one atomic operation
        board[task] = agent
        return f"{agent} takes {task}"
    return f"{agent}: {task} already with {board[task]}"

for agent, task in (("A", "t1"), ("B", "t1"), ("B", "t2"), ("C", "t3")):
    print(claim(agent, task))
```

```output
A takes t1
B: t1 already with A
B takes t2
C takes t3
```

```bench
id: swarm-mesh-resilience
title: Lose an agent
fallback: Remove agents and see whether work still gets done.
```

It survives the loss of any one agent, but it is hard to know who is responsible, when the whole is **finished**, and why something happened. Set global limits on time and cost.

## Practise

<details><summary>What happens if an agent claims a task and crashes?</summary>
It stays claimed for ever unless claims expire.
</details>

## Key terms

* **Atomic claim:** taking a task in a step that nothing can interrupt.
