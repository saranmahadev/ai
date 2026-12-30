The agent writes code, runs it, reads the output and continues. Output and errors are honest feedback.

**You need:** [[Code as a Tool-Calling Interface]].

## Why this works so well

The interpreter cannot be persuaded. It runs what was written and reports exactly where it failed, which gives the agent a precise, free and honest observation at every step. Much of the success of agents on programming tasks comes from this.

## Read the error, fix, rerun

```python
import subprocess, sys
attempts = ["print(sum(prices) / len(prices))",
            "prices = [120, 95, 143]\nprint(round(sum(prices) / len(prices), 1))"]
for n, code in enumerate(attempts, 1):
    run = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=5)
    if run.returncode == 0:
        print(f"attempt {n}: {run.stdout.strip()}")
        break
    print(f"attempt {n}: {run.stderr.strip().splitlines()[-1]}")
```

```output
attempt 1: NameError: name 'prices' is not defined
attempt 2: 119.3
```

A separate process and a timeout help; they are **not** a sandbox ([[Sandboxing and Isolation]]).

## Reading the run

The first attempt assumed a variable that did not exist; the traceback's last line says so, and the second attempt defines it. Sending only that last line keeps the context small, though hard bugs need more of the traceback.

A limit: an error is feedback, silence is not. Code that computes the wrong average runs perfectly. Ask the agent to print intermediate values or to write an assertion, so that a wrong result also speaks.

## State between steps

A persistent session keeps variables, which is convenient and causes confusion when the agent forgets what is already defined. Fresh runs are repeatable.

```bench
id: code-execution-state
title: Keep or reset
fallback: Compare a persistent session with a fresh one each step.
```

## Practise

<details><summary>Code ran without error. Is it correct?</summary>
No: only tests or checks of the result tell you.
</details>

## Key terms

* **Interpreter session:** a running process that keeps state between snippets.
