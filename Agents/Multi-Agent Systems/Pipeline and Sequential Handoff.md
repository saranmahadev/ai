Agents in a line: researcher, then writer, then reviewer. Each takes over from the one before.

**You need:** [[Supervisor-Orchestrator Patterns|Supervisor/Orchestrator Patterns]].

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

## Practise

<details><summary>Where should a human check sit?</summary>
Before the handoff whose errors are most expensive to discover later.
</details>

## Key terms

* **Handoff:** passing control and context to the next agent.
