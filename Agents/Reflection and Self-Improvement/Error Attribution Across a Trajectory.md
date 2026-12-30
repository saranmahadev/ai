A run failed after twenty steps. **Which step** caused it? Fixing the last step often fixes nothing.

**You need:** [[Plan-and-Execute Agents]].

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

## What to record

For each step: the input the model saw, what it chose, the call, the result. Without a trace there is nothing to attribute ([[Observability and Tracing for Agent Runs]] comes later in this course).

Common root causes: a misread result, a lost constraint, a wrong assumption, a tool that failed quietly.

## Practise

<details><summary>The final answer used last year's price. Where do you look?</summary>
At the retrieval step, and whether its result carried a date.
</details>

## Key terms

* **Trajectory:** the sequence of steps in one run.
