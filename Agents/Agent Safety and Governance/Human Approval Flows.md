Some actions should not happen until a person says yes. An **approval flow** pauses the agent at such an action, shows the person exactly what is about to happen, and carries on according to the answer.

**You need:** [[Autonomy Levels and Human Oversight Tiers]].

![The agent proposes an action. A policy lets low-risk ones run, blocks forbidden ones and sends the rest to a person, whose answer resumes the run.](_figures/approval.svg)

## Why not approve everything

Asking about every step sounds safest. In practice a person asked a hundred times a day stops reading and clicks yes, which is worse than not asking, because everyone believes there was a check. Approval is a scarce resource. Spend it on actions that are **costly to get wrong and hard to undo**.

Sort actions before the agent runs ([[Guardrails for Agent Actions]] covers the other checks around them):

| Action | Example | Treatment |
| --- | --- | --- |
| reads only | look up an order | run |
| reversible, small | draft a reply | run, keep a log |
| irreversible or expensive | refund, delete, send | ask |
| never allowed | change who can approve | block in code |

## The gate

The decision is made by **code**, not by asking the model whether it is safe.

```python
FORBIDDEN = {"change_permissions"}
READ_ONLY = {"look_up_order", "draft_reply"}

def decide(tool, args):
    if tool in FORBIDDEN:
        return "block"
    if tool in READ_ONLY or (tool == "refund" and args["amount"] <= 500):
        return "run"
    return "ask"                        # anything unknown is asked about

for tool, args in [("look_up_order", {"id": 7}), ("refund", {"amount": 200}),
                   ("refund", {"amount": 9000}), ("change_permissions", {}), ("send_email", {})]:
    print(f"{decide(tool, args):5} {tool} {args}")
```

```output
run   look_up_order {'id': 7}
run   refund {'amount': 200}
ask   refund {'amount': 9000}
block change_permissions {}
ask   send_email {}
```

The last line matters most: a tool nobody classified is **asked about**, not run.

A limit per action is not enough on its own. Twenty refunds of 400 each pass the rule above. Keep a running total per task and ask when it crosses a limit.

## Pausing and resuming

The person may answer in ten seconds or tomorrow. So the run cannot sit in memory waiting: its state is **saved**, the request is shown to the reviewer, and a later event resumes it.

```python
import json

saved = {}

def propose(run_id, tool, args):
    if decide(tool, args) == "ask":
        saved[run_id] = json.dumps({"tool": tool, "args": args})     # survives a restart if written to disk
        return f"waiting: approve {tool} {args}?"
    return execute(tool, args)

def execute(tool, args):
    return f"done: {tool} {args}"

def resume(run_id, answer, edited=None):
    if run_id not in saved:
        return "nothing is waiting"
    action = json.loads(saved.pop(run_id))                           # pop: an approval is used once
    if answer == "reject":
        return "not done: tell the agent it was refused, and why"
    return execute(action["tool"], edited or action["args"])

print(propose("r1", "refund", {"order": 7, "amount": 9000}))
print(resume("r1", "approve", edited={"order": 7, "amount": 900}))
print(resume("r1", "approve"))
```

```output
waiting: approve refund {'order': 7, 'amount': 9000}?
done: refund {'order': 7, 'amount': 900}
nothing is waiting
```

## Reading the run

The run stopped with a question that names the tool and its arguments. The reviewer did not only say yes: they **changed the amount**, and the changed action is what ran. The second approval found nothing waiting. Without that, a repeated click or a retried network request would refund twice.

## What the reviewer must see

* The **exact action and arguments**, not the agent's summary of them. A summary is written by the thing being checked.
* What it affects and whether it can be undone.
* Why the agent wants to do it, with the source it relied on. If that source is an email from a stranger, the reviewer should see so.
* A way to say **no, because…**, so that the agent can try something else.

## Where it goes wrong

* **The action changes after approval.** Execute the stored arguments, not a fresh request to the model.
* **Silence treated as yes.** A request that times out must count as refused.
* **The agent routes round it,** using a shell or a second tool to do the same thing. Limit what the agent can reach ([[Excessive Agency and Scope Limits]]); the approval is not the only wall.
* **Rubber-stamping.** Watch the approval rate and the time taken. A reviewer approving everything in two seconds is not reviewing.

## Choosing

If mistakes are cheap and undoable, review a sample **afterwards** instead: the agent is not slowed and you still learn where it fails. If a mistake is severe and the volume is high, do not rely on approval at all; remove the capability or make the action reversible, for instance by delaying sends for ten minutes.

## Practise

<details><summary>Why should the policy be code rather than a model's judgement?</summary>
A model can be persuaded by text it reads. Code applies the same rule every time, whatever the conversation says.
</details>

<details><summary>An agent may refund up to 500 without asking. How could it still lose a great deal of money?</summary>
By making many small refunds. A total per task or per day is needed as well as a per-action limit.
</details>

## Key terms

* **Human in the loop:** a design in which a person decides at set points during a run.

Source: Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), on pausing for human feedback at checkpoints.
