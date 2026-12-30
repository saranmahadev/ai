One call produces, another **evaluates** against criteria, and the producer revises until it passes.

**You need:** [[Prompt Chaining]].

## What makes a loop improve

Two conditions: the evaluator can tell good from bad better than chance, and its feedback says **what to change**. "Score 6 out of 10" gives the producer nothing to act on. "Fails for an even-length list: got 3, wanted 2.5" does.

## With a real evaluator

A test suite is the best evaluator. The candidate answers are scripted; the tests really run:

```python
candidates = [
    "def median(xs): return xs[len(xs) // 2]",
    "def median(xs): return sorted(xs)[len(xs) // 2]",
    "def median(xs):\n    s = sorted(xs); n = len(s)\n    return (s[n // 2] + s[(n - 1) // 2]) / 2",
]
tests = [([3, 1, 2], 2), ([4, 1, 3, 2], 2.5), ([7], 7)]

for attempt, code in enumerate(candidates, 1):
    space = {}
    exec(code, space)                                        # never exec untrusted code outside a sandbox
    failures = [(xs, space["median"](list(xs)), want) for xs, want in tests if space["median"](list(xs)) != want]
    print(f"attempt {attempt}: " + (f"fails {failures[0][0]} → got {failures[0][1]}, want {failures[0][2]}" if failures else "all tests pass"))
    if not failures:
        break
```

```output
attempt 1: fails [3, 1, 2] → got 1, want 2
attempt 2: fails [4, 1, 3, 2] → got 3, want 2.5
attempt 3: all tests pass
```

The **failing case** is fed back; that is what makes the next attempt better.

```bench
id: evaluator-optimizer-loop
title: Produce, judge, revise
fallback: Step through rounds of revision against a criterion.
```

It works when criteria are clear and feedback is actionable. With a vague model judge it can loop without improving ([[Self-Refinement and Iterative Critique]]). Always cap the rounds. Source: [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents).

## Reading the attempts

Attempt 1 forgets to sort. Attempt 2 sorts but takes one middle element, which is wrong for even lengths. Attempt 3 averages the two middle elements. Each failure message pointed at the next fix. The candidates were written in advance, so this shows the **shape** of the loop, not a model's ability.

Watch for two failure patterns: oscillation, where fixing one case breaks another (keep every test, not only the last failure), and drift, where a model judge keeps suggesting changes to work that was already fine. Stop when the criteria pass, not when the evaluator runs out of opinions.

## Practise

<details><summary>What if the producer just special-cases the tests?</summary>
Hold back some tests, and review the code.
</details>

## Key terms

* **Evaluator:** the part that judges and explains.
