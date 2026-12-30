Give the agent both: code or APIs where they exist, the screen where nothing else works.

**You need:** [[Code-Execution Agents]] and [[Computer-Use Agents and GUI Grounding]].

## The trade

A script is exact, repeatable, reviewable before it runs and fast. The screen is universal. An agent with both can do each part of a task the better way: compute a report with code, then check how it looks in the application.

## Reliability favours code

```python
for label, per_step, steps in (("click through the interface", 0.95, 20), ("one script", 0.90, 1), ("script plus one click", 0.90 * 0.95, 1)):
    print(f"{label:28} {per_step ** steps:.0%}")
```

```output
click through the interface  36%
one script                   90%
script plus one click        86%
```

(Illustrative rates.) Twenty small steps that are each usually right still fail often.

## Reading the figures

At 95% per action, twenty clicks all succeed only 36% of the time. One script at 90% is far better, even though writing it is harder than clicking once. Those rates are invented, and clicks that are checked and retried do better than this, but the direction holds: fewer, checkable actions beat many fragile ones.

Watch for the agent leaving the two views inconsistent, for example editing a file on disk while the application still holds the old copy and later saves over it.

## Choose per step

| Use code or an API | Use the screen |
| --- | --- |
| bulk or repetitive work | no programmatic access |
| exact data | visual layout matters |
| must be repeatable | a one-off in an old program |

After acting one way, verify the other: run a script, then look at what the user will see.

## Practise

<details><summary>Renaming 500 files: which?</summary>
A script, with a dry run first.
</details>

## Key terms

* **Action space:** everything the agent can do.
