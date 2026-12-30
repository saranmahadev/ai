Split a task into a **fixed sequence** of smaller calls, each using the last one's output, with checks in between.

**You need:** [[Anatomy of an Agent Architecture]].

![Draft, check, then translate; a failed check stops or retries the chain.](_figures/chain.svg)

## Why splitting helps

One prompt that asks for research, drafting, checking and translation makes the model do all of them at once, and instructions compete for attention. Smaller calls each have one job, a shorter prompt and an output you can inspect. When the result is wrong you can see **which link** produced it, and fix that prompt without disturbing the others.

## With a gate

The model calls are scripted stand-ins:

```python
def draft(brief):      return "Our new plan gives 50 GB for 499 rupees." if "plan" in brief else "Hello."
def check(text):       return "rupees" in text and len(text.split()) <= 20
def translate(text):   return "[Hindi] " + text

def chain(brief):
    text = draft(brief)
    if not check(text):
        return "stopped at the gate: " + text
    return translate(text)

print(chain("announce the plan"))
print(chain("say something"))
```

```output
[Hindi] Our new plan gives 50 GB for 499 rupees.
stopped at the gate: Hello.
```

The **gate** is ordinary code. It stops a bad intermediate result from being built on.

## Cost and reliability

If each of k steps succeeds with probability p, the chain succeeds with about pᵏ, unless checks catch failures and retry (the last column assumes the check catches every failure):

```python
for p in (0.95, 0.85):
    print(f"step {p:.0%}: " + "  ".join(f"{k} steps {p ** k:4.0%} (with one checked retry {(1 - (1 - p) ** 2) ** k:4.0%})" for k in (2, 5)))
```

```output
step 95%: 2 steps  90% (with one checked retry 100%)  5 steps  77% (with one checked retry  99%)
step 85%: 2 steps  72% (with one checked retry  96%)  5 steps  44% (with one checked retry  89%)
```

```bench
id: prompt-chaining-gate
title: Chain with a gate
fallback: Step through a chain and see the gate stop a bad result.
```

Use it when a task splits cleanly into known steps. You pay k times the delay for better accuracy per step. Source: [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents).

## Reading the table

Reliability multiplies, so it falls quickly with length: five steps at 85% each succeed together only 44% of the time. A checked retry raises each step to 1 − 0.15² = 97.75%, and the chain to 89%. That is why the gate matters more than the split. Two cautions: a gate only catches what it tests (a wrong price in a well-formed sentence passes), and a retry helps only if the second attempt can differ, so feed the failure reason back.

Do not chain when the steps depend on discoveries you cannot foresee, or when one call already does the job: you would add delay and hand-offs for nothing.

## Practise

<details><summary>What should a gate check first?</summary>
Whatever is cheap and certain: format, required facts, length.
</details>

## Key terms

* **Gate:** a programmatic check between steps.
