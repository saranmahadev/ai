In reinforcement learning no one says which action was right. An agent acts, the world changes, and a number, the **reward**, arrives, sometimes long afterwards.

**You need:** [[Agents and Environments]], [[Markov Chains]] and [[Expectation]].

![An agent sends an action to the environment, which returns a new state and a reward.](_figures/loop.svg)

## Learning to ride a bicycle

Nobody tells you the right angle for your wrists. You act, you wobble or you stay up, and you adjust. The feedback is late, partial and depends on what you chose to try.

## The words

* **State** s: what the agent knows about the situation.
* **Action** a: what it can do.
* **Policy** π: which action to take in each state, possibly at random.
* **Return:** the total reward from now on, with later rewards discounted by γ.

$$G_t = r_{t+1} + \gamma r_{t+2} + \gamma^2 r_{t+3} + \dots$$

## A small world

Reaching G pays +1, falling in the pit P pays −1, every other step costs 0.04, and ## is a wall.

```python
import numpy as np
ROWS, COLS = 3, 4
WALL, GOAL, PIT = (1, 1), (0, 3), (1, 3)
STATES = [(r, c) for r in range(ROWS) for c in range(COLS) if (r, c) != WALL]
MOVES = {"↑": (-1, 0), "↓": (1, 0), "←": (0, -1), "→": (0, 1)}
A = list(MOVES)

def move(s, a):
    r, c = s[0] + MOVES[a][0], s[1] + MOVES[a][1]
    return (r, c) if 0 <= r < ROWS and 0 <= c < COLS and (r, c) != WALL else s

def step(s, a):
    s2 = move(s, a)
    reward = 1.0 if s2 == GOAL else -1.0 if s2 == PIT else -0.04
    return s2, reward, s2 in (GOAL, PIT)

def show(value):
    for r in range(ROWS):
        print("  ".join("  ##" if (r, c) == WALL else "   G" if (r, c) == GOAL else "   P" if (r, c) == PIT else f"{value[(r, c)]}" for c in range(COLS)))

def run(policy, start=(2, 0), gamma=0.95):
    s, total, weight = start, 0.0, 1.0
    for t in range(100):
        s, r, done = step(s, policy(s))
        total += weight * r
        weight *= gamma
        if done:
            break
    return total, t + 1

rng = np.random.default_rng(0)
planned = {(2, 0): "↑", (1, 0): "↑", (0, 0): "→", (0, 1): "→", (0, 2): "→"}
G, steps = run(lambda s: planned[s])
print(f"planned path: return {G:.3f} in {steps} steps")
returns = [run(lambda s: A[rng.integers(4)])[0] for _ in range(5000)]
print(f"random policy: average return {np.mean(returns):.3f}")
```

```output
planned path: return 0.666 in 5 steps
random policy: average return -0.653
```

```bench
id: gridworld-policy
title: Follow a policy
fallback: Set the arrows of a policy on a grid and watch the return it earns.
```

## What makes this hard

* **Delayed reward:** which of many actions deserves the credit?
* **The agent makes its own data:** what it sees depends on what it does.
* **Exploration:** untried actions might be better.

The discount γ keeps endless returns finite and says how much the future matters: a reward k steps away is worth γᵏ.

## Practise

<details><summary>With γ = 0.9, what is a reward of 1 three steps ahead worth, if it is the third reward in the sum?</summary>
0.9² = 0.81.
</details>

## Key terms

* **Policy:** the agent's rule of behaviour.
* **Return:** discounted total reward.
