A **verifier** that is not the generator checks each step or answer, and the loop only accepts what passes.

**You need:** [[Evaluator-Optimizer Loops]].

## Generate many, keep what verifies

Finding is hard; checking can be easy:

```python
import random
random.seed(0)
def propose():                       # an unreliable solver of x*x - 5x + 6 = 0
    return random.randint(-1000, 1000)
def verify(x):
    return x * x - 5 * x + 6 == 0

found, tries = set(), 0
while len(found) < 2 and tries < 20000:
    x = propose(); tries += 1
    if verify(x):
        found.add(x)
print(sorted(found), "after", tries, "proposals")
```

```output
[2, 3] after 1401 proposals
```

A poor generator plus an exact checker gives **correct** answers.

## How good is the verifier?

| Verifier | Trust |
| --- | --- |
| compiler, tests, proof checker | high, for what they cover |
| schema and range checks | catch form, not truth |
| another model | useful, fallible ([[LLM-as-Judge Evaluation]]) |

A loop optimises for **passing the verifier**. If the check is weak, the agent will find the weakness.

## Practise

<details><summary>Tests pass but the feature is wrong. Why?</summary>
The tests did not check what was actually wanted.
</details>

## Key terms

* **Verifier:** an independent check that accepts or rejects.
