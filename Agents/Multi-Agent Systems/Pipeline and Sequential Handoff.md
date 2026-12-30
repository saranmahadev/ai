Agents in a line: researcher, then writer, then reviewer. Each takes over from the one before.

**You need:** [[Supervisor-Orchestrator Patterns|Supervisor/Orchestrator Patterns]].

## When a line makes sense

Stages that happen in a fixed order, each needing a different skill or tool: gather, draft, check. Each stage is simple to test alone, and the hand-off is a natural point to validate work.

## Information is lost at each handoff

```python
facts = {"budget": "50k", "deadline": "Friday", "audience": "new staff", "tone": "plain"}
kept_by = {"researcher": {"budget", "deadline", "audience", "tone"},
           "writer": {"deadline", "audience"},                       # summarises and drops things
           "reviewer": {"audience"}}
current = dict(facts)
for agent, keys in kept_by.items():
    current = {k: v for k, v in current.items() if k in keys}
    print(f"after {agent:10}: {sorted(current)}")
```

```output
after researcher: ['audience', 'budget', 'deadline', 'tone']
after writer    : ['audience', 'deadline']
after reviewer  : ['audience']
```

Pass the **original brief** and a structured record forward, not only the previous agent's prose.

```bench
id: pipeline-handoff-gate
title: Check at each handoff
fallback: Change how often each stage fails and whether a check catches it.
```

A pipeline is really a workflow ([[Prompt Chaining]]) whose steps happen to be agents. If the order is fixed, you may not need agents at all.

## Reading the loss

Four facts enter; after two summaries one is left. The reviewer cannot check the budget or the tone because it never received them. Nobody did anything obviously wrong: each agent kept what seemed relevant to its own job.

Two remedies. Keep a **shared record** that every stage reads and appends to, rather than passing only the latest text. And let each stage **send work back** ("the budget is missing"), which turns a one-way line into a loop that can repair itself, with a limit on rounds.

## Practise

<details><summary>Where should a human check sit?</summary>
Before the handoff whose errors are most expensive to discover later.
</details>

## Key terms

* **Handoff:** passing control and context to the next agent.
