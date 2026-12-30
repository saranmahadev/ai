Decide **per action** how much a person must be involved, by how much harm it could do and whether it can be undone.

**You need:** [[Open-Loop vs. Closed-Loop Behavior]].

| Tier | The person | Example |
| --- | --- | --- |
| suggest | does everything | draft a reply |
| approve each | confirms before acting | send an email |
| approve exceptions | is asked above a limit | refunds under 500 rupees pass |
| monitor | can stop, reviews later | tidy a test environment |

## Why tiers

Asking about everything makes the agent useless and trains people to click "yes". Asking about nothing lets one mistake run unchecked. Tiers spend human attention where it changes outcomes: on actions that are costly, visible to others or irreversible.

## A policy in code

```python
def tier(action, amount=0, reversible=True):
    if action == "read":
        return "allow"
    if not reversible or amount > 500:
        return "ask a person first"
    return "allow and log"

for a in (("read",), ("refund", 200), ("refund", 5000), ("delete", 0, False)):
    print(a, "→", tier(*a))
```

```output
('read',) → allow
('refund', 200) → allow and log
('refund', 5000) → ask a person first
('delete', 0, False) → ask a person first
```

## Reading the policy

Reads pass. A small refund passes and is logged. A large refund and a deletion wait for a person. The **order of the rules** matters: "read" is allowed first, then anything irreversible or large is held, and only the rest goes through.

One weakness to close: a limit per action can be passed by many small actions, so add limits per day and per user. Autonomy can also be raised over time as logs show an action type is handled well, and lowered again after an incident.

## Approval that means something

People approve whatever they are asked to approve all day. Ask **rarely**, show exactly what will happen, and make refusing easy. Watch approval rates: 100% may mean nobody is reading.

## Practise

<details><summary>Who should decide the tier, the model or the code?</summary>
Code and people. A model can be wrong or manipulated about its own risk.
</details>

## Key terms

* **Human in the loop:** a person must act before the agent can.
