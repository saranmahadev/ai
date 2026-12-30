The word "agent" is used for very different things. The useful question is **who decides the next step**.

**You need:** [[From a Single Call to a Loop]].

| | Who decides the steps | Example |
| --- | --- | --- |
| **Assistant** | the user, turn by turn | a chat that drafts an email |
| **Workflow** | code written in advance | classify, then summarise, then file |
| **Agent** | the model, as it goes | "fix this failing test" |

This follows the distinction in Anthropic's [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents), which advises using the simplest option that works.

## Why the distinction matters

It decides how you test and what can go wrong. A **workflow** has a small number of paths, so you can write a test for each and know in advance which tools can run. An **agent** chooses its own path, so two runs of the same request may differ; you can test outcomes over many trials, but you cannot list everything it might do. That is why limits, permissions and logs matter much more for agents.

The categories also blend. A workflow may contain one step that is itself a small agent ("search until you find the policy"), and an assistant may call tools on its own between your messages. Describe a system by what the model is allowed to decide, not by its marketing name.

## Side by side

```python
def workflow(ticket):                                   # fixed path
    kind = "refund" if "refund" in ticket else "other"
    return ["classify", f"look up {kind} policy", "draft reply"]

def agent(ticket):                                      # path depends on what is found
    steps, facts = [], {"order": "delivered late", "policy": "late orders get a refund"}
    if "order" in ticket:
        steps.append("check order → " + facts["order"])
        if "late" in facts["order"]:
            steps.append("read policy → " + facts["policy"])
            steps.append("issue refund (needs approval)")
    return steps or ["answer directly"]

t = "refund for my order please"
print(workflow(t))
print(agent(t))
print(agent("what are your opening hours?"))
```

```output
['classify', 'look up refund policy', 'draft reply']
['check order → delivered late', 'read policy → late orders get a refund', 'issue refund (needs approval)']
['answer directly']
```

## Choose

Workflow when you can write the steps down: it is cheaper, predictable and testable. Agent when the steps depend on what is discovered along the way.

## Reading the output

The workflow runs the same three steps for every refund ticket, whether or not the order was late. The agent looked at the order first, and only then read the refund policy and proposed a refund. For the opening-hours question it did nothing extra. That flexibility is the whole benefit, and it is also the risk: had the order record been wrong, the agent would have acted on it. Note that the refund step is marked as needing approval, a line drawn by the designer and not by the model.

## Practise

<details><summary>Is a chatbot with web search an agent?</summary>
If the model decides whether, what and how often to search, it has some agency. It is a matter of degree.
</details>

## Key terms

* **Workflow:** model calls arranged along a path fixed in code.
