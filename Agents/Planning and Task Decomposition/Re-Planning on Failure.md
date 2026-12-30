Plans meet reality and break. The agent must **notice**, understand why, and change the remaining steps.

**You need:** [[Plan-and-Execute Agents]].

## A trace with a failure

```python
world = {"flight AI-101": "sold out", "flight AI-205": "available", "hotel": "available"}
plan = ["flight AI-101", "hotel"]
done, replans = [], 0

while plan:
    step = plan.pop(0)
    result = world.get(step, "unknown")
    print(f"try {step}: {result}")
    if result == "available":
        done.append(step)
    else:
        replans += 1
        if replans > 2:
            print("give up and ask the user"); break
        plan = ["flight AI-205"] + plan                      # keep the steps that still make sense
print("done:", done, "| replans:", replans)
```

```output
try flight AI-101: sold out
try flight AI-205: available
try hotel: available
done: ['flight AI-205', 'hotel'] | replans: 1
```

It replaced only the failed step and **kept** the rest.

```bench
id: replan-on-failure
title: When a step fails
fallback: Step through a plan that hits a failure and is revised.
```

## Kinds of failure

| Failure | Response |
| --- | --- |
| temporary (timeout) | retry ([[Handling Tool Errors and Retries]]) |
| the step is impossible | find another way |
| an assumption was wrong | re-plan from the current state |
| success reported, nothing happened | verify results ([[Tool Result Verification]]) |

The last is the dangerous one: **silent** failure.

## Practise

<details><summary>What must be remembered when re-planning?</summary>
What has already been done, so it is not repeated (booking two flights, say).
</details>

## Key terms

* **Silent failure:** a failure that looks like success.
