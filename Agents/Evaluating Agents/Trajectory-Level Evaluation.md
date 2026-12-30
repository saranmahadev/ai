Look at **how** the agent got there, not only whether it arrived.

**You need:** [[Error Attribution Across a Trajectory]].

## Why the path matters

An agent may reach the right answer by guessing, by reading data it should not, or after twenty wasted calls. The outcome check passes all three. The path tells you about cost, safety and whether the success will happen again.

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

## Reading the two reviews

The first run asked before deleting. The second searched twice and deleted without asking. If both removed the correct record, an outcome-only score rates them equal, and the second is the one that will one day delete the wrong record.

Write checks for what must **never** happen and what must come **before** what. Those hold across many good solutions, unlike a single expected sequence.

## Rules worth checking in code

Forbidden actions, required order, budgets, reading before writing. Do not require one exact path: several can be right.

## Practise

<details><summary>Why is exact-match against a reference path a poor test?</summary>
It fails good alternative solutions.
</details>

## Key terms

* **Process metric:** a measure of how the task was done.
