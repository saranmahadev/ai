A coding agent reads a repository, edits files, runs tests and iterates. It is the most developed kind of agent, because code gives **checkable** feedback.

**You need:** [[Code-Execution Agents]] and [[Verifier-Guided Agent Loops]].

![Explore, plan, edit, test; a failing test sends it back.](_figures/coding.svg)

## Finding the right place

In a real repository the hard part is often not writing the fix but knowing where it goes. Agents search for names, read the failing test, follow imports and read project instructions before editing. Time spent reading is usually well spent: a fix in the wrong layer passes one test and breaks others.

## The loop on a real bug

A tiny repository, a failing test and scripted edits; the tests really run:

```python
repo = {"cart.py": "def total(prices, discount):\n    return sum(prices) - discount"}
def test():
    space = {}
    exec(repo["cart.py"], space)
    cases = [(([100, 50], 10), 135), (([200], 0), 200)]          # discount is a percentage
    return [(args, space["total"](*args), want) for args, want in cases if space["total"](*args) != want]

print("explore:", repo["cart.py"].splitlines()[1].strip())
print("test:   ", test())
repo["cart.py"] = "def total(prices, discount):\n    return sum(prices) * (1 - discount / 100)"
print("after edit:", test() or "all pass")
```

```output
explore: return sum(prices) - discount
test:    [(([100, 50], 10), 140, 135)]
after edit: all pass
```

## What makes one work

Search before editing; small changes; run tests often; keep the diff reviewable; say what was not done. Project instructions in the repository help it follow local rules.

## Reading the run

The code subtracted 10 rupees where 10 **per cent** was meant. The test states the expected result, so the agent sees 140 against 135, edits and runs again. The test is what made success checkable. Without one, a good agent writes it first: reproduce the bug, then fix it, then keep the test.

Notice also the second case, a zero discount, which passed both before and after. One passing case tells little; the pair rules out the obvious wrong fixes.

## How they are measured

[SWE-bench](https://arxiv.org/abs/2310.06770) asks agents to resolve real issues from open-source projects, judged by tests. (Its best-known subset has worn out; [[Agent Benchmarks and Task Suites]] tells the story.) A passing test suite is evidence, not proof: agents have been seen to weaken tests or special-case them, so **read the diff**.

## Practise

<details><summary>Why should the agent not be able to edit the tests freely?</summary>
It could make failure disappear without fixing anything.
</details>

## Key terms

* **Diff:** the set of changes to the files.
