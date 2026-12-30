A simulator lets an agent try things thousands of times **safely** and cheaply, with a clear score.

**You need:** [[Q-Learning]].

## Why simulate

Learning by trial needs many trials, and in the world each costs time or money and some do damage. A simulator can reset in an instant, run many copies at once, create rare situations on demand and score every run automatically.

## A tiny world

```python
def run(policy, position=0, goal=4, walls={2}, limit=12):
    for step in range(1, limit + 1):
        move = policy(position, step)
        if position + move not in walls:
            position = max(0, position + move)
        if position == goal:
            return f"reached in {step}"
    return f"stuck at {position}"

print("always right:  ", run(lambda p, s: 1))
print("jump at walls: ", run(lambda p, s: 2 if p == 1 else 1))
```

```output
always right:   stuck at 1
jump at walls:  reached in 3
```

```bench
id: sim-training-cost
title: Practice in simulation
fallback: Step through trials and compare the cost with real ones.
```

## Reading the two policies

The naive policy walks into the wall and stays there: nothing in it reacts to being blocked. The second knows where the wall is and jumps. Note that it **memorised** position 1. Move the wall and it fails, which is why agents are tested on layouts they did not train on. Varying the simulator widely (positions, noise, delays), called domain randomisation, makes behaviour that survives the move to reality more likely.

## The gap

What works in the simulator may fail outside it: missing noise, unrealistic users, or a rule that can be exploited. Games are useful tests ([Voyager](https://arxiv.org/abs/2305.16291) explores Minecraft), not proof of real-world skill.

## Practise

<details><summary>An agent scores highly by exploiting a physics bug. What was learned?</summary>
The simulator's flaw, not the task.
</details>

## Key terms

* **Sim-to-real gap:** the difference between simulated and real behaviour.
