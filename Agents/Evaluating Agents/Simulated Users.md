An agent changes flight bookings. How do you test it? A fixed list of questions isn't enough, because the second message depends on its first answer. You'd need people who chat with it a thousand times, patiently, and after each small change once more. So let a **model** play the customer.

**You need:** [[Build a Task Suite]] and [[Success-Rate Metrics and Their Blind Spots]].

## A role with a secret

The simulated user gets a card:

> You are Mia Rossi. You want to move your flight on 12 May to the 14th, in the morning. You'll pay at most 50 more. You don't remember your booking number, but you know the email address. You only tell what you're asked. If it isn't possible, you keep the old flight.

Then the two talk. In the end, nobody asks whether the talk was nice. One looks at the **database**: was the right flight changed, and nothing else? So the result can be checked by a program. That is the idea of τ-bench ([Yao and others, 2024](https://arxiv.org/abs/2406.12045)).

```python
bookings = {"X7": {"name": "Mia Rossi", "day": 12}, "K2": {"name": "Mia Russo", "day": 12}}
flights = {13: 20, 14: 45, 15: 80}                                   # day → extra price
card = {"name": "Mia Rossi", "wants": 14, "limit": 50}

def user(asked):                                                       # says only what is asked for
    return {"name": card["name"], "new day": card["wants"], "price ok?": lambda p: p <= card["limit"]}[asked]

def careful(db):
    name = user("name"); code = next(c for c, b in db.items() if b["name"] == name)
    day = user("new day")
    if user("price ok?")(flights[day]): db[code]["day"] = day
def hasty(db):
    code = next(c for c, b in db.items() if b["name"].startswith("Mia R"))      # near enough
    db[code]["day"] = user("new day")                                         # never mentions the price

def passed(agent, order, limit):
    db = {c: dict(bookings[c]) for c in order}; card["limit"] = limit
    agent(db)
    want = {c: dict(b) for c, b in bookings.items()}
    if limit >= flights[14]: want["X7"]["day"] = 14
    return db == want                                                         # the right change, and nothing besides
cases = [(o, l) for o in (["X7", "K2"], ["K2", "X7"]) for l in (50, 30)]
for agent in (careful, hasty):
    print(f"{agent.__name__:8}", [passed(agent, *c) for c in cases])
```

```output
careful  [True, True, True, True]
hasty    [True, False, False, False]
```

The hasty agent passes **one** of the four, the simplest. If you'd tested only that, it would have looked perfect. The cases differ in things that a person wouldn't think of: who stands first in the table, and what the limit is.

## Once is not enough

An agent that succeeds in 9 of 10 cases sounds good. For a customer, what counts is whether it succeeds **each** time. So run each case several times, and ask: in how many cases did **all** the runs succeed?

```python
for p in (0.95, 0.9, 0.7):
    print(f"success once {p:.0%}:  all of 4 runs {p ** 4:.0%},  all of 8 runs {p ** 8:.0%}")
```

```output
success once 95%:  all of 4 runs 81%,  all of 8 runs 66%
success once 90%:  all of 4 runs 66%,  all of 8 runs 43%
success once 70%:  all of 4 runs 24%,  all of 8 runs 6%
```

Real agents do somewhat better than this table, since some cases are always easy. But the drop is found everywhere, and it's the figure that shows how far something is from being reliable.

## Is the customer believable?

A model playing a user has habits that people don't have:

* **Too helpful.** It gives everything away in the first sentence, and thanks the agent for everything. Real people leave things out, mix things up, and change their minds.
* **Too clean.** No typing errors, no "wait, my son is calling".
* **It forgets its role,** and suddenly offers help itself.
* **It gives up, or never does.**

So write cards for difficult people too: in a hurry, confused, angry, or out to cheat. Limit the number of turns. Then read twenty conversations. If a failure was the **user's** fault, the card needs work, and not the agent.

Compare with real conversations. How long are they? How often does someone ask back? If the simulated ones are half as long, your test is too easy.

## What it's good for

* Before each change: the same 200 cases, overnight, for the price of a lunch.
* Rare and nasty cases that real people seldom supply.
* Comparing two versions, with the same cards.

It doesn't tell you whether people **like** the agent, or what they'll ask that you've never thought of. For that, only real people help. The simulation finds the mistakes you can foresee. So begin with it, go on to a few real users, and turn each new failure into a card.

## Practise

<details><summary>Why is the database compared as a whole, and not only Mia's booking?</summary>
An agent that changes the right booking and deletes another by mistake would otherwise pass.
</details>

<details><summary>Agent and simulated user are the same model. What is the danger?</summary>
They understand each other better than strangers would, and share the same blind spots. Use a different model for the user.
</details>

## Key terms

* **Simulated user:** a model that plays a person with a goal and limited knowledge.
* **Final-state check:** judging by what has changed in the end, and not by the talk.
* **Consistency (pass^k):** the share of cases in which all k runs succeed.
