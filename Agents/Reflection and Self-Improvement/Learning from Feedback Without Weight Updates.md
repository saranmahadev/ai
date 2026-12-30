An agent can improve by **keeping notes** about what went wrong and reading them next time. The model itself does not change.

**You need:** [[Prompting and In-Context Learning]].

## What "learning" means here

The behaviour changes because the next prompt contains something the last one did not. It is immediate, readable and reversible: you can open the notes, see what the agent "learned" and delete a wrong line. Training a model offers none of that, and costs far more.

## Notes between attempts

```python
def attempt(notes):
    if "century rule" in notes:
        return lambda y: y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
    return lambda y: y % 4 == 0                              # first idea of a leap year

notes = []
for trial in (1, 2):
    leap = attempt(notes)
    failed = [y for y, want in ((2024, True), (1900, False), (2000, True)) if leap(y) != want]
    print(f"trial {trial}: failures {failed}")
    if failed:
        notes.append("century rule")                        # a reflection written from the failure
```

```output
trial 1: failures [1900]
trial 2: failures []
```

[Reflexion](https://arxiv.org/abs/2303.11366) (2023) works this way: the agent turns a **feedback signal**, such as test results, into written reflections kept in memory. Its authors report 91% on the HumanEval coding benchmark against 80% for GPT-4 alone at the time.

## Reading the two trials

The first rule treats every fourth year as a leap year and fails on 1900. The failure names the case, a note records the missing century rule, and the second trial passes all three tests. The note here was chosen by the program; a model writing its own reflection may draw the wrong lesson ("1900 is special") that passes the known test and nothing else. Test with cases the reflection never saw.

## Limits

The lesson may be wrong or too specific, notes pile up and crowd the context, and nothing carries over unless they are stored and retrieved ([[Episodic Memory and Experience Logs]]).

## Practise

<details><summary>How does this differ from reinforcement learning?</summary>
No parameters are updated; only the text given to the model changes.
</details>

## Key terms

* **Reflection:** a written lesson drawn from an outcome.
