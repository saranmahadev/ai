**Episodic** memory records what happened: the action, the result, and what was learned, so the next attempt can use it.

**You need:** [[Short-Term vs. Long-Term Agent Memory]].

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

## Kinds of memory

**Episodic:** what happened. **Semantic:** facts ("the user is vegetarian"). **Procedural:** how to do things (a saved recipe or instructions). The [Generative Agents](https://arxiv.org/abs/2304.03442) study combined a memory stream with periodic summaries of it.

A wrong lesson, stored, is repeated confidently. Keep where each memory came from, and let it expire.

## Practise

<details><summary>A command failed once because the network was down. What should be stored?</summary>
The cause too, so the agent does not avoid that command for ever.
</details>

## Key terms

* **Episode:** a record of one action and its outcome.
