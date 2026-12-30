Under different names, agents have the same parts: a **model** that decides, **tools**, a **state**, a **loop** with limits, and **oversight**.

**You need:** [[The Augmented LLM]] and [[Open-Loop vs. Closed-Loop Behavior]].

## The parts

| Part | Job | If missing |
| --- | --- | --- |
| instructions | goal and rules | aimless or unsafe |
| model | chooses the next action | nothing happens |
| tools | affect and observe the world | talk only |
| state | what has happened so far | repeats itself |
| loop control | step, time and cost limits | runs for ever |
| oversight | approval, logs, stop button | mistakes go unnoticed |

## One turn, end to end

Suppose the request is "move my 3 pm meeting to tomorrow".

1. The **instructions** say the agent manages a calendar and must confirm before changing it.
2. The **model** reads the request and asks to search the calendar.
3. The **harness** checks that this tool is allowed, runs it and puts the result into the **state**.
4. The model now sees two 3 pm entries and asks the user which one. The loop pauses here.
5. After the answer, the model proposes the change; **oversight** asks for confirmation; the tool runs; the result is read back.

The model made every choice about *what to try*. Code made every choice about *what is permitted*. Keeping that division clear is most of good agent design.

## Stopping is a feature

```python
def stop_reason(step, spent, finished, repeated):
    if finished:            return "done"
    if step >= 10:          return "step limit"
    if spent >= 0.50:       return "budget limit"
    if repeated >= 3:       return "same action three times: ask a person"
    return None

for state in ((3, 0.04, False, 0), (4, 0.06, False, 3), (10, 0.20, False, 1), (6, 0.51, False, 0), (5, 0.10, True, 0)):
    print(state, "→", stop_reason(*state) or "continue")
```

```output
(3, 0.04, False, 0) → continue
(4, 0.06, False, 3) → same action three times: ask a person
(10, 0.2, False, 1) → step limit
(6, 0.51, False, 0) → budget limit
(5, 0.1, True, 0) → done
```

```bench
id: agent-architecture-anatomy
title: Follow one turn
fallback: Step through the parts of an agent as they handle a request.
```

## Choosing the limits

Each rule above catches a different failure. A step limit stops a wandering run, a budget stops an expensive one (a few steps with huge inputs can cost more than many small ones), and the repeat check catches the agent that keeps retrying the same call. Order matters: `done` is tested first, so a task that finishes on its last allowed step counts as a success.

What happens **at** a limit matters as much as the number. A good agent reports what it completed, what remains and why it stopped, so that a person can continue. Set the numbers from real runs: look at how many steps successful tasks take, and allow a margin above that.

## Practise

<details><summary>Why detect repeated actions?</summary>
A stuck agent often retries the same failing step until the budget runs out.
</details>

## Key terms

* **Harness:** the code around the model that runs the loop and tools.
