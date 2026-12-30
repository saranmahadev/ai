A **value function** says how good a state is. If you know the values, acting well is easy: take the action that leads to the best expected reward plus value.

**You need:** [[Markov Decision Processes]] and [[Expectation]].

## Value iteration

Start with all values zero and apply the optimality equation as an update until nothing changes. It converges because each sweep shrinks the error by at least a factor γ.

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

gamma = 0.95
V = {s: 0.0 for s in STATES}

def q(s, a):
    _, r, done = step(s, a)
    return r + (0 if done else gamma * V[move(s, a)])

for sweep in range(1, 100):
    new = {s: 0.0 if s in (GOAL, PIT) else max(q(s, a) for a in A) for s in STATES}
    change = max(abs(new[s] - V[s]) for s in STATES)
    V = new
    if sweep in (1, 2, 3) or change < 1e-9:
        print(f"sweep {sweep}")
        show({s: f"{v:+.2f}" for s, v in V.items()})
    if change < 1e-9:
        break

print("best actions")
show({s: f"   {max(A, key=lambda a: q(s, a))}" for s in STATES})
```

```output
sweep 1
-0.04  -0.04  +1.00     G
-0.04    ##  -0.04     P
-0.04  -0.04  -0.04  -0.04
sweep 2
-0.08  +0.91  +1.00     G
-0.08    ##  +0.91     P
-0.08  -0.08  -0.08  -0.08
sweep 3
+0.82  +0.91  +1.00     G
-0.11    ##  +0.91     P
-0.11  -0.11  +0.82  -0.11
sweep 6
+0.82  +0.91  +1.00     G
+0.74    ##  +0.91     P
+0.67  +0.74  +0.82  +0.74
best actions
   →     →     →     G
   ↑    ##     ↑     P
   ↑     →     ↑     ←
```

Good news spreads outwards from the goal, one step per sweep.

```bench
id: value-iteration
title: Watch values spread
fallback: Sweep value iteration on a grid and watch values flow back from the goal.
```

## Reading the sweeps

After one sweep only the square next to the goal knows anything (+1.00). Each sweep carries the news one step further, and by sweep 6 every square has its value. The arrows then just point towards the better neighbour.

## Policy iteration

Alternative: evaluate the current policy exactly, make it greedy with respect to those values, repeat. It usually needs very few rounds.

## The catch

Both need P and R. In most real problems the agent does not know them, and the state space is far too large for a table. The first leads to [[Q-Learning]]; the second to approximating values with a network ([[Deep Learning]]).

## Practise

<details><summary>What does a larger step penalty do to the best path?</summary>
It favours shorter routes, even riskier ones.
</details>

## Key terms

* **Greedy policy:** choosing the action with the highest value.
