The basic building block is a model with three additions: **retrieval** to read, **tools** to act and **memory** to keep.

**You need:** [[Parametric vs. Non-Parametric Knowledge]] and [[Structured Output and Tool-Calling APIs]].

![A model in the middle, connected to retrieval, tools and memory.](_figures/augmented.svg)

## What each addition fixes

A model alone has three gaps. It does not know facts that are private or newer than its training, which **retrieval** supplies. It cannot change anything or compute reliably, which **tools** supply. And it forgets everything between calls, which **memory** supplies. All three work the same way underneath: your program puts text into the context, or reads the model's request and does something.

Each addition is also a new way to go wrong: retrieval can bring back the wrong page, a tool can do damage, and memory can keep a mistake for months. Add one when the task needs it, not because the diagram has a box for it. The name and the picture come from Anthropic's [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) (2024).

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

## Following the three requests

The first request is a normal read and the second a write to memory. The third names a tool that was never offered: models sometimes invent tools, and text from a web page or document may try to talk them into it. The dispatcher refuses because the name is not in `allowed`, however persuasive the request was. This is the pattern to copy: **an explicit list of what may run**, checked by ordinary code, with arguments validated before use.

The toy `remember` splits on the first `=` and would crash on input without one. Real tools must treat the model's arguments like input from a stranger.

## Practise

<details><summary>Where should "this agent may not delete" be enforced?</summary>
In the code that executes tools, not in the prompt.
</details>

## Key terms

* **Augmented LLM:** a model with retrieval, tools and memory.
