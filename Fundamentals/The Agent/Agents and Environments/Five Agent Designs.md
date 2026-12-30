There are five classic ways to write the program inside an agent, each fixing a weakness of the one before: react to what you see, remember what you have seen, aim at a goal, weigh how good outcomes are, and learn from experience. Real systems mix them.

**You need:** [[Agents and Environments]].

The names and order follow Russell and Norvig's textbook.

## 1. Simple reflex agent

It maps the **current percept** straight to an action with condition and action rules: *if the square is dirty, clean it*. It is fast and easy to check, and it works whenever the current percept contains everything that matters. When it does not, the agent cannot tell two different situations apart and must treat them the same way.

## 2. Model-based reflex agent

It keeps an **internal state**: its own picture of the parts of the world it cannot currently see, updated using a **model** of how the world changes and what its actions do.

The difference is easy to show with the textbook's vacuum world: two squares, `A` and `B`, and a cleaner that can sense only the square it is on. Score 1 point per clean square per time step, and subtract 1 for every move.

```python
def run(agent, steps=10):
    dirty, at, score, memory = {"A": True, "B": True}, "A", 0, set()
    for _ in range(steps):
        action = agent(at, dirty[at], memory)
        if action == "suck":
            dirty[at] = False
        elif action == "move":
            at = "B" if at == "A" else "A"
            score -= 1
        score += sum(not d for d in dirty.values())
    return score

def reflex(at, is_dirty, memory):
    return "suck" if is_dirty else "move"

def model_based(at, is_dirty, memory):
    if is_dirty:
        return "suck"
    memory.add(at)                     # I now know this square is clean
    return "move" if len(memory) < 2 else "wait"

print("simple reflex:", run(reflex))
print("model-based:  ", run(model_based))
```

```output
simple reflex: 10
model-based:   17
```

The reflex cleaner cannot know the other square is already clean, so it shuttles back and forth for ever, paying for every move. The model-based one remembers, and stops.

## Reading the two scores

Both cleaners clean both squares. The difference, 17 against 10, is entirely wasted movement: without memory, the reflex cleaner has no way to know that the job is finished.

## 3. Goal-based agent

It has an explicit description of what it wants and asks, *what will happen if I do this, and does that get me there?* Choosing a sequence of actions this way is **search** and **planning**, covered in [[Classic AI]]. The gain is flexibility: give the delivery robot a new desk and the same program works, where a reflex agent would need new rules.

## 4. Utility-based agent

A goal is pass or fail. A **utility function** scores *how good* each outcome is, so the agent can prefer a quicker safe route over a slower one, and can weigh a likely small gain against an unlikely disaster. See [[Goals, Utility and Rationality]].

## 5. Learning agent

The first four contain knowledge someone wrote in. A learning agent improves its own parts from experience. The textbook splits it into four pieces:

| Piece | Job | In the delivery robot |
| --- | --- | --- |
| Performance element | chooses actions (any of designs 1 to 4) | drives the robot |
| Critic | says how well things went | notes delivery time and bumps |
| Learning element | changes the performance element | learns which corridor jams at noon |
| Problem generator | suggests informative experiments | tries an unfamiliar route now and then |

[[Machine Learning]] is the study of that learning element.

## Choosing a design

| If… | Then you need at least |
| --- | --- |
| the current percept shows everything that matters | a reflex agent |
| important facts are out of sight | a model of the world |
| what you want changes from task to task | goals |
| outcomes differ in quality or are uncertain | utilities |
| you cannot write the knowledge down in advance | learning |

Use the simplest design that works. Each step up buys ability at the price of computation and of behaviour that is harder to predict and test.

## Key terms

* **Reflex agent:** an agent that chooses from the current percept alone.
* **Model:** the agent's knowledge of how the world changes and what its actions do.
* **Utility function:** a score saying how good each outcome is.
* **Learning agent:** an agent that improves its own parts from experience.
