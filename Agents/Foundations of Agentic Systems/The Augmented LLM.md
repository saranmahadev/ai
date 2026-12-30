The basic building block is a model with three additions: **retrieval** to read, **tools** to act and **memory** to keep.

**You need:** [[Parametric vs. Non-Parametric Knowledge]] and [[Structured Output and Tool-Calling APIs]].

![A model in the middle, connected to retrieval, tools and memory.](_figures/augmented.svg)

## The model only asks

The model never runs anything. It **requests**; your code executes and returns the result:

```python
import json
MEMORY = {}
def search(q):    return {"leave": "24 days a year"}.get(q, "nothing found")
def remember(k):  MEMORY[k.split("=")[0]] = k.split("=")[1]; return "saved"

requests = ['{"tool": "search", "input": "leave"}', '{"tool": "remember", "input": "name=Asha"}',
            '{"tool": "delete_all", "input": ""}']                  # what a model might emit
allowed = {"search": search, "remember": remember}
for raw in requests:
    call = json.loads(raw)
    tool = allowed.get(call["tool"])
    print(call["tool"], "→", tool(call["input"]) if tool else "refused: not an allowed tool")
print("memory:", MEMORY)
```

```output
search → 24 days a year
remember → saved
delete_all → refused: not an allowed tool
memory: {'name': 'Asha'}
```

That dispatcher is where permissions live.

## Practise

<details><summary>Where should "this agent may not delete" be enforced?</summary>
In the code that executes tools, not in the prompt.
</details>

## Key terms

* **Augmented LLM:** a model with retrieval, tools and memory.
