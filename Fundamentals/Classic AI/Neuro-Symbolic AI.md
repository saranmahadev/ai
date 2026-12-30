A learned model is good at **recognising** things and weak at **guaranteeing** things. Rules are the opposite. **Neuro-symbolic AI** joins them: learning turns messy input into symbols, and logic reasons over the symbols.

**You need:** [[Logic and Knowledge Representation]] and [[Rules vs Learning]].

![A network reads the image into digits with probabilities; a rule checks them and picks the best reading that is allowed.](_figures/neurosymbolic.svg)

## Why join them

| | Learning | Rules |
| --- | --- | --- |
| handles messy input | yes | no |
| needs examples | many | none |
| can explain a decision | poorly | step by step |
| always obeys a constraint | no | yes |

## A rule that corrects perception

A system reads a handwritten sum, "? + ? = ?". The reader is uncertain. Arithmetic is not.

```python
from itertools import product

# what a digit reader might report: probability of each candidate
first  = {3: 0.90, 8: 0.10}
second = {1: 0.55, 7: 0.45}
total  = {10: 0.95, 4: 0.05}          # this one was read clearly

alone = (max(first, key=first.get), max(second, key=second.get), max(total, key=total.get))
print("each read on its own:     ", alone, "valid sum?", alone[0] + alone[1] == alone[2])

allowed = [(a, b, c) for a, b, c in product(first, second, total) if a + b == c]
best = max(allowed, key=lambda t: first[t[0]] * second[t[1]] * total[t[2]])
print("best reading that is valid:", best)
print("valid readings:", allowed)
```

```output
each read on its own:      (3, 1, 10) valid sum? False
best reading that is valid: (3, 7, 10)
valid readings: [(3, 1, 4), (3, 7, 10)]
```

## Reading the result

Read separately, the digits give 3 + 1 = 10, which is impossible. The rule rules it out, and the evidence picks 3 + 7 = 10. The reader's second choice was right.

## Ways of combining

| Pattern | Example |
| --- | --- |
| learn, then reason | read a form, then apply eligibility rules |
| reason, with learned guidance | game search guided by a network, as in AlphaGo ([[Adversarial Search]]) |
| model writes, checker verifies | a language model proposes a proof or a program, and a proof checker or tests decide |
| rules inside training | penalise outputs that break a constraint |

The third pattern is common today, because the checker makes a fallible generator trustworthy for the thing it checks.

## Where it goes wrong

* A wrong or incomplete rule is enforced **confidently**. If the form allows exceptions the rule does not know, valid cases are rejected.
* If the true reading is not among the candidates, the rule picks a wrong one that fits.
* Writing rules for open-ended language is the problem that limited [[Expert Systems and Their Limits]].

Use it where part of the task has firm rules: money, schedules, law, code.

## Practise

<details><summary>Why did the rule not simply make the reader better?</summary>
It adds knowledge the images do not contain: which combinations are possible.
</details>

<details><summary>When would no valid reading exist, and what should the system do?</summary>
When the input is wrong or badly read. It should say so and ask a person, not force an answer.
</details>

## Key terms

* **Neuro-symbolic:** combining learned networks with explicit logic or rules.
