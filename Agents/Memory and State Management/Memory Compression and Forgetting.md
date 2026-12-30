Context fills up. Something must be **summarised, moved out or dropped**, and the choice decides what the agent can still do.

**You need:** [[Episodic Memory and Experience Logs]].

## Compact, but keep what matters

```python
history = ["goal: migrate the database, do not delete any table",
           "listed 12 tables", "looked at table users", "looked at table orders",
           "error: orders has a duplicate key", "looked at table items"]

naive = history[-3:]
pinned = [h for h in history if h.startswith(("goal:", "error:"))]
others = [h for h in history if h not in pinned]
compact = pinned + [f"summary: {len(others) - 1} earlier steps done"] + others[-1:]
print("keep last 3:", naive)
print("compacted:  ", compact)
```

```output
keep last 3: ['looked at table orders', 'error: orders has a duplicate key', 'looked at table items']
compacted:   ['goal: migrate the database, do not delete any table', 'error: orders has a duplicate key', 'summary: 3 earlier steps done', 'looked at table items']
```

Keeping only recent turns drops the **goal** and its constraint. Pin goals, constraints and open problems.

```bench
id: memory-compression
title: Fit it in
fallback: Change how much is kept and see what is lost.
```

## Forgetting on purpose

Expire old facts, delete on request, and never store secrets. Summaries lose detail and can introduce errors, so keep the originals where possible.

## Practise

<details><summary>Why is summarising a summary risky?</summary>
Errors and omissions accumulate with each pass.
</details>

## Key terms

* **Compaction:** replacing history with a shorter version.
