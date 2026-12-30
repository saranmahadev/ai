A model remembers nothing between calls. **Short-term** memory is what you keep in the context during a task; **long-term** memory is what you store outside it and fetch later.

**You need:** [[Anatomy of an Agent Architecture]].

![Short-term memory is in the context window; long-term memory is a store that is written to and searched.](_figures/memory.svg)

| | Short-term | Long-term |
| --- | --- | --- |
| lives in | the context | files, database, index |
| lasts | one task | across tasks |
| limit | the window | storage |
| risk | gets crowded | gets stale or wrong |

## The window forgets

```python
history = []
def remember(turn, keep=3):
    history.append(turn)
    return history[-keep:]                       # what the model would actually see

for turn in ("my name is Asha", "I am vegetarian", "book a table", "for Friday", "near the office"):
    visible = remember(turn)
print(visible)
print("knows the diet:", any("vegetarian" in t for t in visible))
```

```output
['book a table', 'for Friday', 'near the office']
knows the diet: False
```

The fact that matters for booking a table has slid out. It needed to be **written down** somewhere durable.

```bench
id: short-term-vs-long-term-memory
title: What stays in view
fallback: Change the window size and see which facts are still visible.
```

## Practise

<details><summary>Should every message go into long-term memory?</summary>
No. Store what will be useful later, and only what the user would expect you to keep.
</details>

## Key terms

* **Context window:** the text a model can see in one call.
