An agent needs a way to choose. A **goal** says which outcomes count as success. A **utility** gives every outcome a number, so they can be ranked. A **rational** agent picks the action whose expected result is best, given what it knows at the time.

**You need:** [[Agents and Environments]] and [[PDA Loop]].

## From goals to utilities

"Deliver the parcel" is a goal: a route either achieves it or not. But several routes may achieve it, one quicker, one safer, one that uses less battery. To compare them the agent needs a single number for each, and that number is the utility.

## Rational is not the same as right

Rationality is judged on the **choice**, using the information available when it was made. It is not judged on luck.

* A robot takes the corridor that is clear 95% of the time and finds it blocked. The choice was rational; the outcome was bad.
* A robot takes a corridor it was told is usually blocked, and happens to sail through. A good outcome, a poor choice.

Rationality also allows ignorance. It does not require knowing everything, but it does include **gathering information** when that is cheap and could change the decision, such as looking before crossing.

## Weighing chances

When results are uncertain, weigh each by its probability. The result is the **expected value**:

```text
expected value = P(A) × value of A + P(B) × value of B + …
```

The robot has three ways to reach the far wing of a building:

| Route | Usual time | Energy | Chance of a hold-up | Hold-up length |
| --- | --- | --- | --- | --- |
| Main corridor | 25 s | 6 units | 30% | 20 s |
| Back passage | 35 s | 0 units | 5% | 10 s |
| Lift | 40 s | 4 units | 2% | 15 s |

```python
routes = {"main corridor": (25, 6, 0.30, 20),
          "back passage":  (35, 0, 0.05, 10),
          "lift":          (40, 4, 0.02, 15)}

def expected_time(name):
    usual, _, p, extra = routes[name]
    return usual + p * extra

def best(time_weight, energy_weight):
    cost = lambda n: time_weight * expected_time(n) + energy_weight * routes[n][1]
    return min(routes, key=cost)

for name in routes:
    print(f"{name}: {expected_time(name):.1f} s on average")
print("only time matters:  ", best(1, 0))
print("energy is precious: ", best(1, 3))
```

```output
main corridor: 31.0 s on average
back passage: 35.5 s on average
lift: 40.3 s on average
only time matters:   main corridor
energy is precious:  back passage
```

No route is best on its own. The options did not change; what the agent values did.

## Reading the two winners

When only time counts, the main corridor's 31 seconds wins despite its frequent hold-ups. Make energy precious and its 6 units rule it out, leaving the back passage. Writing the utility is therefore a design decision with consequences, not a detail.

## Explore the trade-off

```bench
id: route-chooser
title: Choosing a route
fallback: Three routes are scored from sliders for how much the agent cares about time, cost and risk. The best route changes as the priorities change.
```

The bench tells the same story as a commute, with a highway, back roads and a train in place of the robot's three routes, and the same numbers.

**Try this**

1. Press **In a hurry**, **On a budget** and **Hates surprises**. Which route wins each time?
2. Set time to 5 and cost to 0, and slide risk from 0 to 10. When does the winner change?
3. Find priorities where the three routes score nearly the same. What does that say about the choice?

**What you should notice:** the decision is made jointly by what the agent can do and what it values.

## Going further

An average can hide what matters most. [[Expected Utility and Risk]] shows when the route with the best average is the wrong one, and what information is worth. [[When Goals Go Wrong]] shows what happens when the number being maximised is not quite what you meant.

## Key terms

* **Goal:** a description of the outcomes that count as success.
* **Utility:** a number saying how good an outcome is to the agent.
* **Expected value:** the average of the possible results, weighted by their probabilities.
* **Rational agent:** one that chooses the action with the best expected performance given what it knows.
