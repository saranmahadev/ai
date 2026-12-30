**Episodic** memory records what happened: the action, the result, and what was learned, so the next attempt can use it.

**You need:** [[Short-Term vs. Long-Term Agent Memory]].

## Why keep episodes

Without a record, an agent meets every problem for the first time, and can repeat yesterday's mistake today. An episode needs enough to be useful later: the situation, what was tried, what happened and, if known, why.

## A log that changes behaviour

```python
log = []
def act(task, options):
    failed = {e["action"] for e in log if e["task"] == task and not e["ok"]}
    action = next(o for o in options if o not in failed)          # skip what did not work before
    ok = action != "pip install"                                  # this project needs another command
    log.append({"task": task, "action": action, "ok": ok})
    return action, ok

for run in (1, 2):
    print(f"run {run}:", act("install dependencies", ["pip install", "uv sync"]))
```

```output
run 1: ('pip install', False)
run 2: ('uv sync', True)
```

```bench
id: episodic-memory-log
title: Learn from the log
fallback: Change how many past episodes are kept and see whether mistakes repeat.
```

## Reading the two runs

In run 1 nothing is known, so the first option is tried and fails. Run 2 reads the log, skips it and succeeds. No model parameter changed.

The rule used here is deliberately naive: one failure bans an action for that task. A real system should weigh how often and how recently it failed, and whether conditions have changed, or it will steadily lose options. It should also record successes, and say which project or user an episode belongs to, so that one project's habits are not applied to another.

## Kinds of memory

**Episodic:** what happened. **Semantic:** facts ("the user is vegetarian"). **Procedural:** how to do things (a saved recipe or instructions). The [Generative Agents](https://arxiv.org/abs/2304.03442) study combined a memory stream with periodic summaries of it.

A wrong lesson, stored, is repeated confidently. Keep where each memory came from, and let it expire.

## Practise

<details><summary>A command failed once because the network was down. What should be stored?</summary>
The cause too, so the agent does not avoid that command for ever.
</details>

## Key terms

* **Episode:** a record of one action and its outcome.
