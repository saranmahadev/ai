What the agent **can** do shapes what it does, well or badly.

**You need:** [[Kinds of Environments]].

## The designer's main choice

The set of actions defines what the agent can express and what it can break. It is often easier to improve an agent by changing its actions than its model.

## Granularity

```python
for name, actions_needed, per_action in (("move mouse, press, release", 30, 0.99), ("click(element)", 10, 0.98), ("book_train(from, to, date)", 1, 0.93)):
    print(f"{name:28} {actions_needed:2} steps → {per_action ** actions_needed:.0%}")
```

```output
move mouse, press, release   30 steps → 74%
click(element)               10 steps → 82%
book_train(from, to, date)    1 steps → 93%
```

(Illustrative.) Too fine: long chains that break. Too coarse: fast, but the agent cannot handle anything unforeseen.

```bench
id: action-space-granularity
title: Big actions or small
fallback: Change the size of each action and compare success.
```

## Reading the numbers

Thirty primitive moves at 99% each succeed 74% of the time; one high-level booking action succeeds 93%. But `book_train` only books trains. When the user wants to change a seat, the high-level set has no answer. Practical designs offer a few strong actions for the common work and a general one, under tighter control, for the rest.

## A casebook of failures

| What happens | Design cause | Fix |
| --- | --- | --- |
| deletes files to "tidy up" | a broad delete exists | narrow it, require confirmation |
| invents a tool or argument | names unclear | strict schemas, list valid values |
| repeats one failing action | no feedback from it | return informative errors |
| works around a block | the goal is reachable unsafely | enforce limits outside the model |
| stops too early | no way to report "cannot" | provide one |

## Practise

<details><summary>Why include an "ask the user" action?</summary>
Without it, guessing is the only way forward when information is missing.
</details>

## Key terms

* **Granularity:** how much one action does.
