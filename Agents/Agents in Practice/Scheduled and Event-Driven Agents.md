Most agents wait for a message. Some should begin by themselves: each morning at seven, when an invoice comes in, when a server reports an error. Nobody is sitting in front of them. That changes more than one might think, for no one sees when something goes wrong.

**You need:** [[Long-Running Agents]] and [[Handling Tool Errors and Retries]].

## Two ways to wake up

* **By the clock:** "every weekday at 7". Simple, and good for summaries and checks.
* **By an event:** something has happened. Faster, and there's only work when there's something to do.

Often a plain program in front saves most of the cost. It checks every five minutes whether there's anything new, for nothing, and only then wakes the agent.

## Twice, or never

Messages get lost, and they get delivered twice. Nearly all systems for events promise "**at least** once". So the same invoice will arrive a second time some day. An agent that pays it again has done real harm.

The remedy is a memory of what has been done, with a key from the **event**, and not from the run:

```python
done = {}
def handle(event, pay):
    key = ("pay", event["invoice"])
    if key in done:
        return f"{event['invoice']}: already done, skipped"
    done[key] = "started"                                    # note it before acting
    done[key] = pay(event)
    return f"{event['invoice']}: {done[key]}"

paid = []
pay = lambda e: paid.append(e["amount"]) or f"paid {e['amount']}"
for event in ({"invoice": "R-17", "amount": 120}, {"invoice": "R-18", "amount": 80}, {"invoice": "R-17", "amount": 120}):
    print(handle(event, pay))
print("total paid:", sum(paid))
```

```output
R-17: paid 120
R-18: paid 80
R-17: already done, skipped
total paid: 200
```

Why note it **before**? If the program dies in the middle of paying, you find "started" without an end. Then you don't know whether the money has gone. Don't simply try again. Ask the bank, or a person.

## Don't start yourself

An agent answers each new email. Its answer goes to another agent that does the same. By the morning, there are 4,000 emails. Or: an agent reacts to changed files, and changes files.

* Ignore events that you caused **yourself**.
* A ceiling per hour: at most 20 runs. Then stop, and report.
* One job at a time for each object. Two runs on the same customer get in each other's way.

If a hundred errors come at once, don't start a hundred agents. **Collect** for a minute, and give one agent the whole lot. It may see the common cause.

## Nobody is there to ask

In a chat, an agent in doubt can ask back. At three in the morning it can't. So fix beforehand:

| | Without asking | Only as a proposal |
| --- | --- | --- |
| reading, summarising, sorting | yes | |
| drafts, labels, notes | yes, if easily undone | |
| sending, paying, deleting | | yes, and a person releases it in the morning |

An agent that runs alone should have **fewer** rights than one with somebody watching, and not more ([[Autonomy Levels and Human Oversight Tiers]]). Keep in mind that events come from outside. Anyone can send an email, and so give your agent work, and words to read ([[Prompt Injection in Agent Contexts]]).

## Silence is ambiguous

No message this morning. Was there nothing to report, or has the agent been dead for three weeks?

* Have a **sign of life** sent: "Checked 214 items, nothing unusual."
* Let another, quite simple program watch: if there's no sign by 7:30, raise the alarm.

And the reverse: if it reports 30 things each day, nobody will read them by the second week. Only report what someone has to **act** on. Put the rest in a place where you can look it up. Ask from time to time whether anybody still reads the morning report. If not, switch it off.

## Practise

<details><summary>An agent runs at 7 each day, and today's run lasts until 7 tomorrow. What happens?</summary>
Without protection, two run at the same time and do the same work. Let the new one see that the old one is still running, and have it stop or wait.
</details>

<details><summary>Why is the time of arrival a bad key for recognising an event?</summary>
The second delivery of the same event has another time. The key must come from the thing itself, such as the invoice number.
</details>

## Key terms

* **Trigger:** what starts a run: a time or an event.
* **At-least-once delivery:** every event arrives, and some arrive twice.
* **Idempotent:** doing it twice has the same effect as doing it once.
* **Heartbeat:** a regular sign that something is still running.
