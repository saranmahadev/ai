Plans meet reality and break. The agent must **notice**, understand why, and change the remaining steps.

**You need:** [[Plan-and-Execute Agents]].

## Noticing comes first

An agent can only re-plan if it knows something failed. Give every step an **expected result** (a booking reference, a passing test, a file that exists) and compare. Without that, "sold out" is just more text in the history, and the next step carries on as if the flight were booked.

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

## Repair or start again

The run above kept the hotel step and swapped only the flight: a **local repair**. That is right when the rest of the plan does not depend on the failed step. Here it might: a later flight could arrive after hotel check-in closes. So after a repair, check the steps downstream of it. Re-plan from scratch when a basic assumption has gone (the dates themselves are impossible).

The cap of two re-plans stops an agent from trying every flight for ever. When it gives up, it should say what it did achieve and what it needs from the person.

## Checking what depended on the failed step

```python
arrival = {"flight AI-101": 14, "flight AI-205": 23}        # arrival hour
checkin_closes = 22

def check(flight):
    hour = arrival[flight]
    ok = hour < checkin_closes
    print(f"{flight}: lands {hour}:00, hotel check-in closes {checkin_closes}:00 ->", "plan holds" if ok else "arrange late check-in or change hotel")

for flight in arrival:
    check(flight)
```

```output
flight AI-101: lands 14:00, hotel check-in closes 22:00 -> plan holds
flight AI-205: lands 23:00, hotel check-in closes 22:00 -> arrange late check-in or change hotel
```

Every action in the repaired run succeeded, and the trip would still have gone wrong at the hotel door. Recording **why** each step was in the plan, here "the room must be reachable after landing", is what lets the agent see which other steps a change puts in doubt.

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
