Systems of agents fail in ways single agents cannot: waiting, looping, contradicting and each assuming someone else checked.

**You need:** [[Swarm and Peer-to-Peer Coordination]].

## Detect a deadlock

```python
def find_cycle(waiting_for):
    for start in waiting_for:
        seen, node = [], start
        while node in waiting_for and node not in seen:
            seen.append(node)
            node = waiting_for[node]
        if node in seen:
            return seen[seen.index(node):] + [node]
    return None

print(find_cycle({"planner": "coder", "coder": "reviewer", "reviewer": "planner"}))
print(find_cycle({"planner": "coder", "coder": "reviewer"}))
```

```output
['planner', 'coder', 'reviewer', 'planner']
None
```

## What goes wrong in practice

A study of over 1,600 traces, [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657), sorts 14 failure types into three groups: **system design**, **misalignment between agents** and **task verification**.

Defences: a turn limit, timeouts, one owner per decision, shared facts instead of retellings, and a final check against the original goal.

## Practise

<details><summary>Two agents thank each other for ever. What stops it?</summary>
A turn limit and a stopping rule owned by code, not by the agents.
</details>

## Key terms

* **Deadlock:** each party waiting for another, so none moves.
