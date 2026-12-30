Before building, list **what could go wrong**, who could cause it and what stops it.

**You need:** [[Prompt Injection in Agent Contexts]] and [[Sandboxing and Isolation]].

## Why write it down

Risks considered only after an incident are expensive. An hour with these questions usually finds the dangerous tool that was added for convenience, while it is still cheap to remove.

## Five questions

1. What can it **read**? Which of that did a stranger write?
2. What can it **do**? Which actions cannot be undone?
3. Where can data **go**?
4. Who is affected if it is wrong or tricked?
5. How would you **notice**, and how do you stop it?

## A worked pass

Take a support agent that reads customer emails, looks up orders and issues refunds. It reads text strangers wrote; it can move money; data can leave in its replies. The top threat follows directly: an email that talks it into refunding or disclosing. Controls: refunds above a limit need approval, order lookups are restricted to the sender's own account, and replies go only to the sender.

Each control should be something you can **test**. Write the malicious email, run it, and keep it in the task suite.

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
