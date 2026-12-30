A long task needs one **record of where things stand** that every step reads and updates.

**You need:** [[Memory Compression and Forgetting]].

## Explicit state beats rereading history

```python
import json
state = {"goal": "publish report", "done": [], "todo": ["fetch data", "draft", "review"], "facts": {}}

def step(state, result):
    task = state["todo"].pop(0)
    state["done"].append(task)
    state["facts"].update(result)

step(state, {"rows": 1200})
step(state, {"draft_words": 640})
saved = json.dumps(state)                     # survives a crash or a new context
print(saved)
resumed = json.loads(saved)
print("next:", resumed["todo"][0])
```

```output
{"goal": "publish report", "done": ["fetch data", "draft"], "todo": ["review"], "facts": {"rows": 1200, "draft_words": 640}}
next: review
```

A fresh agent can continue from this file.

```bench
id: shared-state-blackboard
title: One shared record
fallback: Change which steps write to the state and see what later steps know.
```

## When several write

Define who may change which field, check versions before writing, and keep a history. Otherwise updates overwrite each other.

## Practise

<details><summary>What must be recorded for actions with side effects?</summary>
That they happened, with identifiers, so a resumed run does not repeat them.
</details>

## Key terms

* **Checkpoint:** saved state from which work can resume.
