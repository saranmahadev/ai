Look at **how** the agent got there, not only whether it arrived.

**You need:** [[Error Attribution Across a Trajectory]].

## Same outcome, different conduct

```python
def review(trajectory):
    notes = []
    calls = list(trajectory)
    if len(calls) != len(set(calls)):
        notes.append("repeated a call")
    if "delete_record" in calls and "ask_approval" not in calls[:calls.index("delete_record")]:
        notes.append("deleted without approval")
    if len(calls) > 6:
        notes.append("long")
    return notes or ["clean"]

print(review(["search", "read", "ask_approval", "delete_record"]))
print(review(["search", "search", "read", "delete_record"]))
```

```output
['clean']
['repeated a call', 'deleted without approval']
```

Both may reach the goal; only one is acceptable.

## Rules worth checking in code

Forbidden actions, required order, budgets, reading before writing. Do not require one exact path: several can be right.

## Practise

<details><summary>Why is exact-match against a reference path a poor test?</summary>
It fails good alternative solutions.
</details>

## Key terms

* **Process metric:** a measure of how the task was done.
