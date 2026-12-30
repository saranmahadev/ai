Planning costs time and tokens, and a detailed plan built on wrong assumptions is waste.

**You need:** [[Plan-and-Execute Agents]].

## What a plan assumes

A plan is a bet that you know enough, now, to decide later steps. It pays when that is true. When the first observation is likely to change everything, such as debugging an unknown error or exploring an unfamiliar website, the detail written in advance is thrown away, and may even mislead: an agent can keep following a plan that the evidence has already contradicted.

## Expected cost

```python
def expected(plan_cost, step_cost, steps, p_plan_wrong):
    planned = plan_cost + steps * step_cost + p_plan_wrong * (plan_cost + 0.5 * steps * step_cost)
    reactive = steps * step_cost * 1.5                        # more wandering without a plan
    return planned, reactive

for p in (0.05, 0.3, 0.8):
    planned, reactive = expected(plan_cost=5, step_cost=2, steps=10, p_plan_wrong=p)
    print(f"plan wrong {p:4.0%}: planning {planned:5.1f}   reacting {reactive:5.1f}")
```

```output
plan wrong   5%: planning  25.8   reacting  30.0
plan wrong  30%: planning  29.5   reacting  30.0
plan wrong  80%: planning  37.0   reacting  30.0
```

(A simple model with made-up costs.) Planning pays when plans usually hold; the more the world surprises you, the less an early plan is worth.

```bench
id: planning-vs-reactive
title: Plan or react
fallback: Change how often plans fail and compare costs.
```

## Reading the model

The planned cost is the plan, plus the steps, plus, when the plan is wrong, a second plan and half the steps again. The reactive cost is the steps with 50% extra wandering. They break even near a 30% chance of the plan being wrong: below it planning wins (25.8 against 30), well above it reacting does (37 against 30). The exact crossover depends on the made-up costs; the direction does not.

## Rules of thumb

* Short task or unknown territory: just act and look.
* Long task, known structure, costly mistakes: plan, and revise it.
* Explore first, **then** plan: read the files before proposing changes.

## Practise

<details><summary>Which should debugging an unfamiliar error use first?</summary>
React: reproduce it and look before planning a fix.
</details>

## Key terms

* **Reactive agent:** one that chooses each action from the latest observation.
