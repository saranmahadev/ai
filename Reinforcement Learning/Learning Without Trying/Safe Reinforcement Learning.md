A delivery robot is rewarded for speed. The quickest route goes across a crowded floor. You don't want a trade-off here, where enough speed can buy a collision. You want a **limit**: never more than this much risk, however much reward is on offer.

**You need:** [[Designing Rewards]] and [[Constraints and Lagrange Multipliers]].

## A second number, not a smaller reward

The tempting fix is to subtract: reward minus a hundred times the risk. Now you must guess the hundred. Too small, and the robot takes the risk. Too large, and it never moves. And the right number changes when the task changes.

Better: keep **two** numbers. A reward to maximise, and a **cost** with a budget that must not be exceeded. This is a constrained Markov decision process.

The price of breaking the limit doesn't have to be guessed. It can be **found**, by the method of [[Constraints and Lagrange Multipliers|Lagrange]]: start at zero, raise it whenever the budget is broken, lower it when there is room.

```python
import numpy as np
routes = {"across the floor": (10.0, 0.20), "round the edge": (7.0, 0.02), "wait for a gap": (4.0, 0.00)}
budget = 0.05                                                        # at most 5 near-misses in 100 trips
names = list(routes); reward = np.array([routes[n][0] for n in names]); cost = np.array([routes[n][1] for n in names])

lam = 0.0
for step in range(4001):
    score = reward - lam * cost
    p = np.exp(score * 3) / np.exp(score * 3).sum()                  # a soft choice among the routes
    lam = max(0.0, lam + 0.5 * (p @ cost - budget))                  # too risky? raise the price of risk
    if step in (0, 50, 500, 4000):
        print(f"step {step:5}: price of risk {lam:6.1f}   chosen " +
              "  ".join(f"{n} {v:.0%}" for n, v in zip(names, p)) + f"   risk {p @ cost:.3f}")
```

```output
step     0: price of risk    0.1   chosen across the floor 100%  round the edge 0%  wait for a gap 0%   risk 0.200
step    50: price of risk    3.8   chosen across the floor 100%  round the edge 0%  wait for a gap 0%   risk 0.200
step   500: price of risk   19.3   chosen across the floor 20%  round the edge 80%  wait for a gap 0%   risk 0.056
step  4000: price of risk   19.6   chosen across the floor 17%  round the edge 83%  wait for a gap 0%   risk 0.050
```

Nobody chose the price. It rose until the risk sat at the budget, and stopped there. Notice the result: a **mixture**. The safest route alone would waste reward; the quickest alone would break the limit.

## Averages are not guarantees

This keeps the **expected** cost within budget. It says nothing about the worst trip. If one collision is unacceptable, an average of 0.05 is no comfort.

So for real harms, two further layers:

* **A shield.** A plain program that sits between the policy and the world, and refuses actions that are known to be dangerous. It needs no learning and can be read by a person. Everything that can be written as a rule belongs here, not in the reward.
* **Safe exploration.** During learning, the agent tries things by design. That is fine in a simulator and not on a factory floor. Train in simulation, start with the recorded behaviour of a careful human ([[Imitation Learning]]), and let the shield stand while it learns.

## The limits of the limit

* **You must be able to measure the cost.** "Made someone uncomfortable" has no sensor.
* **Early on, everything is guesswork.** The agent's own estimate of risk is poor exactly when it matters most, so it may break the budget while learning it.
* **The budget is a judgement about people,** and belongs to whoever answers for the outcome, not to whoever writes the code ([[Thresholds, Costs and Trade-offs]]).
* **What you left out is free.** A robot with a budget for collisions and nothing else may learn to block a corridor instead.

## Practise

<details><summary>The budget is raised from 0.05 to 0.20. What happens to the price of risk?</summary>
It falls, perhaps to zero, and the quick route is taken more often. The price exists only to hold the limit.
</details>

<details><summary>Why is a shield better than a very large penalty for the same action?</summary>
A penalty is learned, and can be outweighed by enough reward. A shield simply refuses, from the first step, and you can read the rule.
</details>

## Key terms

* **Constrained MDP:** a reward to maximise and a separate cost to keep within a budget.
* **Shield:** code that blocks unsafe actions before they reach the world.
* **Safe exploration:** trying things out without causing harm while learning.
