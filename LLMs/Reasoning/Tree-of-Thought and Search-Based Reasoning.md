A single chain commits to each step. **Search** tries several continuations, judges them and backs up from dead ends.

**You need:** [[Chain-of-Thought Prompting]] and [[Greedy and Beam Search Decoding]].

## Why search

In a single chain an early bad choice cannot be undone: the model carries on and arrives somewhere wrong, often without noticing. Search keeps the earlier state, so it can abandon a branch and try another.

## Make 24

Combine four numbers with + − × ÷ to reach 24. Each "thought" replaces two numbers by their result:

```python
from fractions import Fraction
from itertools import permutations

tried = 0
def solve(items):
    global tried
    if len(items) == 1:
        return items[0][1] if items[0][0] == 24 else None
    for i, j in permutations(range(len(items)), 2):
        (a, x), (b, y) = items[i], items[j]
        rest = [items[k] for k in range(len(items)) if k not in (i, j)]
        for value, text in ((a + b, f"({x}+{y})"), (a - b, f"({x}-{y})"), (a * b, f"({x}*{y})"), (a / b if b else None, f"({x}/{y})")):
            if value is not None:
                tried += 1
                found = solve(rest + [(value, text)])
                if found:
                    return found

answer = solve([(Fraction(n), str(n)) for n in (4, 9, 10, 13)])
print(answer, "found after", tried, "steps")
```

```output
((4-10)*(9-13)) found after 1097 steps
```

Here the proposer is brute force and the judge is exact. In [Tree of Thoughts](https://arxiv.org/abs/2305.10601) a language model **proposes** steps and also **judges** which states are promising, which prunes the tree.

```bench
id: tree-of-thought-search
title: Explore the branches
fallback: Expand a tree of partial solutions and compare search with a single chain.
```

## Reading the run

(4 − 10) × (9 − 13) is (−6) × (−4) = 24. Brute force needed 1,097 steps for four numbers. A good proposer and judge would try far fewer, which is the point of using a model for them, at the risk that the judge discards the only branch that works, here one that goes through two negative numbers.

## Cost

Many model calls per question, and a poor judge prunes the right branch. Use it when mistakes are recoverable by backtracking.

## Practise

<details><summary>What makes this easier than open-ended writing?</summary>
A clear test says when the goal is reached.
</details>

## Key terms

* **Search tree:** partial solutions and their continuations.
