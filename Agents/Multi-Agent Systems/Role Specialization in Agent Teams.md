Give each agent its own **instructions, tools and context**: for example one that may only read, and one that may write.

**You need:** [[Supervisor-Orchestrator Patterns|Supervisor/Orchestrator Patterns]].

## What a role consists of

Instructions, a set of tools, the information it is given and the form of its output. Change only the first and you have mostly the same agent with a different voice.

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

## Reading the permissions

The researcher cannot write and the reviewer cannot edit, **whatever their instructions say**, because the check is in code. This limits the damage from a mistake or an injected instruction in a page the researcher reads.

Keep the number of roles small. Each one adds hand-offs, where information is lost, and roles modelled on a company chart often split work that needed to stay together. Add a role when you can say what it sees or can do that another cannot.

## Practise

<details><summary>Why give the reviewer a fresh context?</summary>
So it judges the work, not the reasoning that led to it.
</details>

## Key terms

* **Role:** an agent's instructions plus the tools and information it has.
