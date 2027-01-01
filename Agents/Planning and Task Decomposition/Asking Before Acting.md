Sometimes the best next action is a question. An agent that guesses what you meant can do an hour of excellent work on the wrong thing.

**You need:** [[Goal Decomposition into Subtasks]] and [[Expected Utility and Risk]].

## Why agents guess

"Book me a table for Friday" leaves out the time, the city, the number of people and the budget. A language model is trained to continue, so it fills the gaps with something plausible. The result looks complete, which hides the fact that four decisions were made for you.

Asking about all four is no better. Someone who has to answer ten questions may as well have booked the table.

## When a question is worth it

Compare two costs. Asking costs the person's attention, every time. Not asking costs something only when the guess is wrong: the chance of a wrong guess times the cost of undoing it.

```python
def decide(name, p_wrong, cost_if_wrong, cost_to_ask=1.0):
    risk = p_wrong * cost_if_wrong
    return f"{name:26} risk {risk:5.1f} → {'ask' if risk > cost_to_ask else 'assume, and say so'}"

print(decide("file format of a summary", 0.50, 1))
print(decide("which of two customers", 0.30, 40))
print(decide("delete old backups?", 0.05, 500))
print(decide("city, when it is on file", 0.02, 30))
```

```output
file format of a summary   risk   0.5 → assume, and say so
which of two customers     risk  12.0 → ask
delete old backups?        risk  25.0 → ask
city, when it is on file   risk   0.6 → assume, and say so
```

(Costs are in units of one interruption, and invented.) The format guess is wrong half the time and still not worth a question, because changing it is trivial. Deleting backups is almost certainly what was meant, and is worth a question anyway.

So it is not uncertainty that justifies a question. It is **uncertainty about something expensive**.

## Three things to do before asking

1. **Look.** If the calendar, the file or the earlier conversation has the answer, asking is rude. Most questions a person finds annoying could have been looked up.
2. **Assume out loud.** For cheap choices, pick one and say so: "I've assumed a table for two; tell me if not." The person corrects only what matters.
3. **Gather the questions.** One message with two questions beats two messages an hour apart.

## Asking well

Offer choices, and say what you will do by default:

> There are two customers named R. Iyer: Chennai (last order Tuesday) and Pune (last order 2024). Which one? I'll wait, because the refund can't be reversed.

It shows what was found, makes the answer one word, and explains why it matters. Compare "Could you please clarify the customer?"

## Where it goes wrong

* **Asking permission instead of a question.** "Shall I go on?" after every step is not caution; it moves the work back to the person.
* **Asking late.** The ambiguity was visible in the first sentence, and the question comes after forty steps. Check for missing decisions **before** starting.
* **No way to ask.** If the agent's only tools are actions, it must guess. Give it an explicit "ask the user" action ([[Action-Space Design and Its Failure Modes]]).
* **Nobody is there.** An agent running overnight cannot wait for an answer. It should do the parts that do not depend on it, take the reversible option where there is one, and list the open questions at the end.

## Practise

<details><summary>An agent is 95% sure which database to clean up. Should it ask?</summary>
If the clean-up cannot be undone, yes. A one-in-twenty chance of destroying the wrong database costs far more than one question.
</details>

<details><summary>Why is stating an assumption often better than asking?</summary>
It costs the person nothing when the assumption is right, and lets them correct it when it is wrong, while the work continues.
</details>

## Key terms

* **Underspecified task:** a request that leaves out decisions needed to do it.
