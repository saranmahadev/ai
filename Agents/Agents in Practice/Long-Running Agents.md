A task that takes hours does not fit in one context window, and the process running it will sometimes crash. A **long-running agent** is built so that a fresh start, with no memory, can read what was left behind and carry on.

**You need:** [[Short-Term vs. Long-Term Agent Memory]] and [[Observability and Tracing for Agent Runs]].

![Each session reads the saved notes and task list, does one item, checks it, and writes the result back for the next session.](_figures/sessions.svg)

## Why one long conversation fails

The transcript grows with every step, and each model call pays to read all of it. Eventually it no longer fits. Summarising it (**compaction**) helps but loses detail. And if the machine restarts, a conversation held in memory is simply gone.

Anthropic's engineers [describe two failures](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) when a capable coding agent was left to run across many windows: it tried to do **too much at once** and ran out halfway, leaving broken work behind; and later, seeing that much had been done, it **declared the job finished** when it was not.

The fix is to move the state **out of the conversation** and into files.

| What is kept | Answers |
| --- | --- |
| a task list, each item marked passed or not | what is left? |
| a progress log | what happened, and what was tried? |
| version control | what changed, and how do I go back? |

## A run that survives being stopped

Each session below starts knowing nothing. It reads the file, does **one** item, checks it, and saves.

```python
import json, os, tempfile

path = os.path.join(tempfile.mkdtemp(), "state.json")
with open(path, "w") as f:
    json.dump({"items": [{"name": n, "passed": False} for n in ("parse", "total", "report")], "log": []}, f)

def check(name):                        # stands in for running that item's tests
    return name != "total" or os.path.exists(path + ".fixed")

def session(number):
    state = json.load(open(path))                            # the only memory there is
    todo = [i for i in state["items"] if not i["passed"]]
    if not todo:
        return "nothing left"
    item = todo[0]
    item["passed"] = check(item["name"])                     # the check decides, not the agent
    state["log"].append(f"session {number}: {item['name']} {'passed' if item['passed'] else 'FAILED'}")
    with open(path + ".tmp", "w") as f:
        json.dump(state, f)
    os.replace(path + ".tmp", path)                          # all or nothing: never a half-written file
    return state["log"][-1]

print(session(1))
print(session(2))
open(path + ".fixed", "w").close()      # someone, or the next session, fixes the bug
print(session(3))
print(session(4))
print(session(5))
```

```output
session 1: parse passed
session 2: total FAILED
session 3: total passed
session 4: report passed
nothing left
```

## Reading the sessions

Session 2 failed on `total` and said so in the log. Session 3, with no memory of session 2, found `total` still unpassed and returned to it. Nothing marked an item done without the check passing, which is the guard against declaring victory early.

The file is written to a temporary name and then renamed. A crash during the write leaves the old state whole, not half of a new one.

## Not doing things twice

A crash can fall **between** doing something and recording it. On restart the agent does it again. Reading a file twice is harmless; sending a payment twice is not. Give each action a key made from the task and step, and have the system that performs it refuse a repeated key. Such an action is called **idempotent**.

```python
sent = {}

def pay(key, amount):
    if key in sent:
        return f"already paid ({key})"
    sent[key] = amount
    return f"paid {amount} ({key})"

print(pay("task-9/step-3", 250))
print(pay("task-9/step-3", 250))       # the retry after a crash
```

```output
paid 250 (task-9/step-3)
already paid (task-9/step-3)
```

## Where it goes wrong

* **Notes that lie.** "Feature done" written without testing misleads every later session. Record what was verified, and how.
* **Editing the goalposts.** An agent that can edit the task list or delete tests can make anything pass. Let it change only the status, and review the diffs.
* **Drift.** Small wrong turns add up over hours. Commit often, so there is a known good point to return to.
* **Runaway cost.** A loop that never succeeds will spend for ever. Limit sessions, time and money, and alert a person ([[Cost and Latency of Agent Loops]]).

## When to build this

For a task of a few minutes, none of it is worth the trouble: retry from the start. Build saved state when redoing the work is expensive, when actions touch the outside world, or when the task outlasts a context window.

## Practise

<details><summary>Why start a fresh session instead of only compacting the old one?</summary>
A fresh session with a clear hand-over is not weighed down by a long, lossy history. It also has to work after a crash, so the hand-over must be good enough anyway.
</details>

<details><summary>The agent crashed after sending an email but before saving. What prevents a second email?</summary>
A key for that step which the sending system remembers, so the repeated request is refused.
</details>

## Key terms

* **Compaction:** replacing a long history with a shorter summary of it.
* **Idempotent action:** one that has the same effect however many times it is repeated.
