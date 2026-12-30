A large goal is turned into **subtasks** with a known order: some must wait for others.

**You need:** [[Anatomy of an Agent Architecture]].

## Why break a goal down

"Arrange the trip" cannot be acted on: no tool does it. Decomposition turns it into steps that each map to an action and have a result you can check. It also exposes order (no visa without bookings), shows what can run at the same time, and gives you points at which to stop and review.

## A plan is a dependency graph

```python
from graphlib import TopologicalSorter
needs = {"choose dates": set(), "book flights": {"choose dates"}, "book hotel": {"choose dates"},
         "apply for visa": {"book flights", "book hotel"}, "pack": {"apply for visa"}}

ts = TopologicalSorter(needs)
ts.prepare()
wave = 1
while ts.is_active():
    ready = sorted(ts.get_ready())
    print(f"wave {wave}: {ready}")
    ts.done(*ready)
    wave += 1
```

```output
wave 1: ['choose dates']
wave 2: ['book flights', 'book hotel']
wave 3: ['apply for visa']
wave 4: ['pack']
```

Tasks in the same wave can run **in parallel**.

![Dates first; flights and hotel together; then visa; then packing.](_figures/plan.svg)

## Reading the waves

The sorter releases a task only when everything it needs is done, so the four waves are the shortest possible schedule: however many workers you have, this plan takes four rounds, because its longest chain of dependencies has four tasks. Speeding up means shortening that chain, for example by applying for the visa with a provisional booking where the rules allow it.

## Good subtasks

* Each has a clear result that can be **checked**.
* Small enough to do in one go, not so small that planning costs more than doing.
* Dependencies are explicit.

A model writes the list; code should validate it: every dependency exists and there are no cycles (the sorter above raises an error on one).

## A failure to expect

The plan omits a step nobody mentioned (does the visa need a photo?). Plans are hypotheses; see [[Re-Planning on Failure]].

## How to judge a plan before running it

Ask of each step: what does it produce, how will I know it succeeded, and what happens if it cannot be done? A step with no answer to the second question ("research the options") tends to run for ever or be declared done too early. Then ask what is **missing**: most planning errors are omissions, which no dependency check can find.

## Practise

<details><summary>Why check the plan for cycles?</summary>
Two tasks waiting on each other would stall the agent for ever.
</details>

## Key terms

* **Dependency:** a task that must finish before another can start.
