Before building, list **what could go wrong**, who could cause it and what stops it.

**You need:** [[Prompt Injection in Agent Contexts]] and [[Sandboxing and Isolation]].

## Five questions

1. What can it **read**? Which of that did a stranger write?
2. What can it **do**? Which actions cannot be undone?
3. Where can data **go**?
4. Who is affected if it is wrong or tricked?
5. How would you **notice**, and how do you stop it?

## Score and sort

```python
threats = [  # (threat, likelihood 1-5, impact 1-5, control)
    ("injected email forwards documents", 3, 5, "no outbound tool while reading mail"),
    ("deletes the wrong records",         2, 5, "approval for deletes, backups"),
    ("loops and runs up a bill",          4, 2, "step and spend limits"),
    ("states a wrong refund policy",      3, 3, "answer only from policy, cite it"),
]
for name, likely, impact, control in sorted(threats, key=lambda t: -t[1] * t[2]):
    print(f"{likely * impact:2}  {name:34} → {control}")
```

```output
15  injected email forwards documents  → no outbound tool while reading mail
10  deletes the wrong records          → approval for deletes, backups
 9  states a wrong refund policy       → answer only from policy, cite it
 8  loops and runs up a bill           → step and spend limits
```

Scores are rough judgement; use them to order the work. A rare, **catastrophic** threat deserves attention beyond its product.

## Keep it alive

Revisit when a tool or data source is added, test the attacks you listed, and add real incidents.

## Practise

<details><summary>You add a web-browsing tool. What changes?</summary>
Untrusted content and possibly an outbound channel: repeat questions 1 and 3.
</details>

## Key terms

* **Threat model:** a structured account of risks and controls.
