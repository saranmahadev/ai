Give each agent its own **instructions, tools and context**: for example one that may only read, and one that may write.

**You need:** [[Supervisor-Orchestrator Patterns|Supervisor/Orchestrator Patterns]].

## The useful difference is what each can do

```python
ROLES = {"researcher": {"search", "read"}, "coder": {"read", "write", "run"}, "reviewer": {"read", "comment"}}
def attempt(role, action):
    return f"{role} {action}: " + ("allowed" if action in ROLES[role] else "refused")

for role, action in (("researcher", "read"), ("researcher", "write"), ("reviewer", "write"), ("coder", "run")):
    print(attempt(role, action))
```

```output
researcher read: allowed
researcher write: refused
reviewer write: refused
coder run: allowed
```

A title in a prompt ("you are a senior architect") changes tone more than ability. Real specialisation comes from **tools, permissions, knowledge and clean context**. A reviewer that did not write the code, and sees only the result, is more likely to notice problems.

## Practise

<details><summary>Why give the reviewer a fresh context?</summary>
So it judges the work, not the reasoning that led to it.
</details>

## Key terms

* **Role:** an agent's instructions plus the tools and information it has.
