More agents mean more calls, more handoffs and more ways to lose information. Use them when the task **splits**, not by default.

**You need:** [[Coordination Failures and Deadlock]].

## What has been measured

| Source | Finding |
| --- | --- |
| [Anthropic's research system](https://www.anthropic.com/engineering/multi-agent-research-system) | 90.2% better than one agent on an internal research evaluation; such systems used about 15 times the tokens of a chat |
| [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296) | across 260 configurations, from 80.8% better on decomposable financial reasoning to 70% worse on sequential planning |
| [MAST study](https://arxiv.org/abs/2503.13657) | gains on popular benchmarks are often minimal |

These are results for particular systems and tasks, as published by their dates.

## Decide

```python
def recommend(independent_parts, shared_context_needed, value_high, single_agent_success):
    if single_agent_success > 0.85:     return "one agent: already good enough"
    if shared_context_needed:           return "one agent: splitting would lose context"
    if independent_parts < 2:           return "one agent: nothing to divide"
    if not value_high:                  return "one agent: extra tokens are not worth it"
    return "try several, and compare on your own tasks"

print(recommend(5, False, True, 0.55))
print(recommend(1, True, True, 0.55))
print(recommend(4, False, False, 0.60))
```

```output
try several, and compare on your own tasks
one agent: splitting would lose context
one agent: extra tokens are not worth it
```

(The 0.85 threshold is illustrative.) Reading many independent sources splits well. Editing one codebase, where every change affects the others, usually does not.

## Practise

<details><summary>What is the fair baseline for a multi-agent system?</summary>
A single agent given the same total tokens and tools.
</details>

## Key terms

* **Decomposable task:** one with parts that can be done independently.
