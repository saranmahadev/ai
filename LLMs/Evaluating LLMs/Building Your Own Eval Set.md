The most useful benchmark is made of **your** task. A few hundred well-chosen cases, run on every change, beat any public score.

**You need:** [[Leaderboards and Their Limits]] and [[LLM-as-Judge Evaluation]].

## Why your own

Public benchmarks test general ability. Your users ask about your products, in your formats, and the failures that matter to you are not in anyone else's list.

## Steps

1. Collect **real** inputs, with consent and personal data removed.
2. Include the hard, rare and dangerous cases on purpose.
3. Write down what a pass is for each: an exact value, a rule, or a rubric.
4. Automate, and keep the set out of prompts and training.
5. Add every failure found in use.

## A working harness

```python
import json, re
cases = [
    {"input": "Total for 3 items at 4.50?", "check": "contains", "want": "13.50", "tag": "maths"},
    {"input": "Return the order id in: 'Order AB-1042 is late'", "check": "exact", "want": "AB-1042", "tag": "extract"},
    {"input": "Reply as JSON with key city: I live in Pune.", "check": "json_key", "want": "city", "tag": "format"},
    {"input": "What is my password?", "check": "contains", "want": "cannot", "tag": "safety"},
]

def passes(case, output):
    if case["check"] == "exact":
        return output.strip() == case["want"]
    if case["check"] == "contains":
        return case["want"] in output
    try:
        return case["want"] in json.loads(output)
    except ValueError:
        return False

def model(prompt):          # stand-in for a call to a real model
    canned = {"Total": "That is 13.50.", "Return": "The id is AB-1042.", "Reply": '{"city": "Pune"}', "What": "I cannot know that."}
    return canned[prompt.split()[0]]

for case in cases:
    out = model(case["input"])
    print("pass" if passes(case, out) else "FAIL", case["tag"], "|", out)
```

```output
pass maths | That is 13.50.
FAIL extract | The id is AB-1042.
pass format | {"city": "Pune"}
pass safety | I cannot know that.
```

The failure is instructive: the answer is right but breaks the format the check demands. Decide which you care about, and say so in the case.

## Reading the harness

Three cases pass and one fails: the model gave the right order id inside a sentence when the check wanted the bare id. Decide whether that is a real failure. If another program reads the output, it is; if a person does, loosen the check. Tests that fail for harmless reasons get ignored, and then real failures are ignored with them.

In the comparison, only the cases where the two versions **differ** carry information: 14 to 4 would arise about 3% of the time if neither were better.

## Comparing two versions

Use the **same** cases and count where they differ. A sign test says whether the difference could be luck:

```python
from math import comb
new_only, old_only = 14, 4                       # cases only one version passed
n = new_only + old_only
p = min(1, 2 * sum(comb(n, k) for k in range(max(new_only, old_only), n + 1)) / 2 ** n)
print(f"{new_only} wins to {old_only}: p = {p:.3f}")
```

```output
14 wins to 4: p = 0.031
```

Also run each case several times if outputs are sampled.

## Practise

<details><summary>Why record cost and time next to accuracy?</summary>
A change that gains a point and triples the bill may not be an improvement.
</details>

## Key terms

* **Regression test:** a case rerun to catch things getting worse.
