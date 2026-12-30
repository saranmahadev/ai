A run failed after twenty steps. **Which step** caused it? Fixing the last step often fixes nothing.

**You need:** [[Plan-and-Execute Agents]].

## Symptom and cause are far apart

The step that raises the error is often only where an earlier mistake became visible. A wrong file read at step 3 may produce a wrong total at step 9 and a failed test at step 20. Patching step 20 hides the fault; the next task hits it again.

## Find the first bad state

If you can check the state after any step, **binary search** finds where it went wrong:

```python
states_ok = [True] * 13 + [False] * 7          # state after each of 20 steps; broken from step 14
low, high, checks = 0, len(states_ok) - 1, 0
while low < high:
    mid = (low + high) // 2
    checks += 1
    if states_ok[mid]:
        low = mid + 1
    else:
        high = mid
print(f"first bad step: {low + 1}, found with {checks} checks instead of up to 20")
```

```output
first bad step: 14, found with 4 checks instead of up to 20
```

This assumes a broken state **stays** broken. If it can recover, check step by step.

## Reading the search

Each check asks "was the state still good after step m?" and halves the range, so 20 steps need about four or five checks. It works because the run is a sequence of states that goes from good to bad once. Checking a state may itself need a person or a test, which is why fewer checks matter.

Having found step 14, ask **why** it went wrong: was the input it saw already misleading (blame retrieval or an earlier summary), or was the input fine and the choice poor (blame the model or the instructions)? The fix differs. A useful test is to rerun step 14 alone with corrected input and see whether it then behaves.

## What to record

For each step: the input the model saw, what it chose, the call, the result. Without a trace there is nothing to attribute ([[Observability and Tracing for Agent Runs]] comes later in this course).

Common root causes: a misread result, a lost constraint, a wrong assumption, a tool that failed quietly.

## Practise

<details><summary>The final answer used last year's price. Where do you look?</summary>
At the retrieval step, and whether its result carried a date.
</details>

## Key terms

* **Trajectory:** the sequence of steps in one run.
