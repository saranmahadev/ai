Harm often comes from an agent being **able** to do far more than its task needs. OWASP lists this as [Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/).

**You need:** [[Designing Tools for Agent Reliability]].

## Why it happens

Broad access is the easy path: one powerful key, one general tool, "it might need it later". Each extra capability is one more thing a confused or manipulated agent can use, and it costs nothing until the day it is used.

## Three kinds

| Excess of | Example | Fix |
| --- | --- | --- |
| functionality | a mail reader that can also send | separate tools |
| permission | an admin database account | read-only, least privilege |
| autonomy | deletes without asking | approval |

## Grant per task

```python
ALL = {"read_orders", "refund", "delete_user", "send_email", "read_docs"}
def grant(task):
    return {"answer a shipping question": {"read_orders", "read_docs"},
            "process a refund": {"read_orders", "refund"}}.get(task, set())

for task in ("answer a shipping question", "process a refund"):
    print(f"{task}: can {sorted(grant(task))}; cannot {len(ALL - grant(task))} others")
```

```output
answer a shipping question: can ['read_docs', 'read_orders']; cannot 3 others
process a refund: can ['read_orders', 'refund']; cannot 3 others
```

## Reading the grants

Each task gets two of the five capabilities. An unknown task gets none, so the default is **refuse**, not allow. That default matters more than the table itself.

In a real system the grant should come from who the user is and what they asked for, be issued for a limited time, and be enforced by the service being called, so that a bug in the agent's own code cannot widen it.

The agent should act with the **user's** permissions, never more.

## Practise

<details><summary>Why are limits in the prompt not enough?</summary>
The model can ignore or be talked out of them. Code cannot.
</details>

## Key terms

* **Least privilege:** only the access the task requires.
