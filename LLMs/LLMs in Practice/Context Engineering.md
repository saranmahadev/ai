A model answers from what is in front of it. **Context engineering** is deciding what goes into the window, in what order, within a budget.

**You need:** [[System Prompts and Prompt Templates]] and [[Context Rot and Lost-in-the-Middle Effects]].

![Instructions, tools, documents, memory, history and the question share one limited window.](_figures/context.svg)

## Why it is a discipline of its own

Prompt writing is about wording. In a system with tools, documents and history, most of the window is assembled by code, and what that code includes decides the answer.

## Fill it by priority

```python
budget = 4000
parts = [  # (name, tokens, priority: lower is kept first)
    ("instructions", 600, 0), ("question", 80, 0), ("tool descriptions", 900, 1),
    ("retrieved passage 1", 700, 2), ("retrieved passage 2", 700, 3), ("recent turns", 900, 2),
    ("older turns", 2500, 5), ("retrieved passage 3", 700, 4),
]
used, kept = 0, []
for name, tokens, _ in sorted(parts, key=lambda p: p[2]):
    if used + tokens <= budget:
        used += tokens
        kept.append(name)
print(f"{used} of {budget} tokens:", kept)
print("left out:", [p[0] for p in parts if p[0] not in kept])
```

```output
3880 of 4000 tokens: ['instructions', 'question', 'tool descriptions', 'retrieved passage 1', 'recent turns', 'retrieved passage 2']
left out: ['older turns', 'retrieved passage 3']
```

## Reading the allocation

The items are added in order of importance until 3,880 of 4,000 tokens are used; older turns and a third passage are left out. Importance is a choice written in code, so it can be tested. Leave room for the reply, and log what was excluded: "why did it not know that?" is often answered by that list.

## Principles

* **Relevant, not maximal.** Extra text costs money and attention.
* **Stable first, changing last,** to reuse the cache ([[KV-Cache Reuse Across Sessions]]).
* **Summarise or drop** old turns and bulky tool output.
* **Label sources,** so instructions and untrusted documents stay distinct.
* **Test changes** on the eval set.

## Practise

<details><summary>A tool returns 50,000 tokens of logs. What now?</summary>
Filter or summarise before adding it, and let the model ask for more.
</details>

## Key terms

* **Context budget:** the tokens available, divided among the parts.
