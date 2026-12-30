A simulator lets an agent try things thousands of times **safely** and cheaply, with a clear score.

**You need:** [[Q-Learning]].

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

## The gap

What works in the simulator may fail outside it: missing noise, unrealistic users, or a rule that can be exploited. Games are useful tests ([Voyager](https://arxiv.org/abs/2305.16291) explores Minecraft), not proof of real-world skill.

## Practise

<details><summary>An agent scores highly by exploiting a physics bug. What was learned?</summary>
The simulator's flaw, not the task.
</details>

## Key terms

* **Sim-to-real gap:** the difference between simulated and real behaviour.
