An agent will make mistakes. Whether a mistake is a nuisance or a disaster depends on a choice made earlier, by whoever designed its tools: can the action be **previewed**, and can it be **undone**?

**You need:** [[Designing Tools for Agent Reliability]] and [[Handling Tool Errors and Retries]].

## Make the mistake cheap

You can lower the chance of a mistake, with better prompts and better models, and you will never reach zero. You can also lower its **cost**. A wrongly archived email is found in the archive. A wrongly deleted one is gone.

Three designs do this, from strongest to weakest:

| Design | Example |
| --- | --- |
| **Undo**: the action keeps what it replaced | move to a bin for 30 days; keep old versions |
| **Delay**: the action waits before it is final | emails leave after ten minutes unless cancelled |
| **Compensate**: a second action makes up for the first | refund a charge; send a correction |

The last is weaker because the first action did happen. The customer saw the charge.

## A dry run

Before a large change, have the tool report what it **would** do, without doing it. Here an agent was told to "clear out the old test files".

```python
import fnmatch

files = {"test_old.txt": 1, "test_data.csv": 2, "latest_results.csv": 3, "contest_entry.doc": 4}
trash = {}

def delete(pattern, dry_run=True):
    hits = [f for f in files if fnmatch.fnmatch(f, pattern)]
    if dry_run:
        return f"would delete {len(hits)}: {hits}"
    for f in hits:
        trash[f] = files.pop(f)                 # move, do not destroy
    return f"deleted {len(hits)}; restore() brings them back"

def restore():
    files.update(trash); n = len(trash); trash.clear()
    return f"restored {n}"

print(delete("*test*"))
print(delete("test_*"))
print(delete("test_*", dry_run=False), "| left:", sorted(files))
print(restore(), "| left:", sorted(files))
```

```output
would delete 4: ['test_old.txt', 'test_data.csv', 'latest_results.csv', 'contest_entry.doc']
would delete 2: ['test_old.txt', 'test_data.csv']
deleted 2; restore() brings them back | left: ['contest_entry.doc', 'latest_results.csv']
restored 2 | left: ['contest_entry.doc', 'latest_results.csv', 'test_data.csv', 'test_old.txt']
```

The first pattern catches `latest_results.csv` and `contest_entry.doc`, because "latest" and "contest" both contain "test". It is the kind of slip that looks correct until you see the list. The preview costs one call and turns an accident into a correction.

Two details do the work. `dry_run` is **on by default**, so forgetting the argument is harmless. And the real deletion moves files to a bin, so even a wrong confirmed call can be reversed.

## Undoing several steps

An agent booked a flight, then a hotel, and then the visa was refused. To return to the start it must undo the steps **in reverse order**: cancel the hotel, then the flight. Databases give a group of changes this all-or-nothing behaviour automatically. Across separate companies nobody does it for you, so the agent needs a record of each step done and the action that reverses it. This pattern is called a **saga**, from a [1987 paper](https://doi.org/10.1145/38713.38742) on long-running database work.

Undo steps can fail as well. When one does, stop and tell a person exactly what was and was not reversed.

## Where it goes wrong

* **The preview goes stale.** Between the dry run and the real one, new files arrive. Act on the **list** that was approved, not on the pattern.
* **The undo is a fiction.** A message that somebody has read cannot be unsent. Treat such actions as irreversible and ask first ([[Human Approval Flows]]).
* **The agent can empty the bin.** Then nothing is recoverable. Keep permanent deletion out of its tools.

## Practise

<details><summary>Why should a dry run be the default rather than an option?</summary>
Then the mistake of forgetting it does no harm. A safe default protects exactly the callers who were not being careful.
</details>

<details><summary>Which is better for an agent that edits documents: asking before each edit, or keeping versions?</summary>
Keeping versions. Edits are frequent and cheap to reverse, so a question each time wastes attention.
</details>

## Key terms

* **Dry run:** reporting what an action would do without doing it.
* **Compensating action:** a later action that makes up for an earlier one.
* **Saga:** a series of steps, each paired with the action that reverses it.
