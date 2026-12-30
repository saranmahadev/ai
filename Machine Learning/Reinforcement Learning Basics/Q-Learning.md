**Q-learning** (Watkins, 1989) learns how good each action is in each state from experience alone, with no model of the world.

**You need:** [[Value Functions]], [[Bandits and Exploration]] and [[The Learning Loop]].

## The update

Q(s, a) estimates the return for taking a in s and acting well afterwards. After each step:

$$Q(s,a) \leftarrow Q(s,a) + \alpha\,\big[r + \gamma\max_{a'}Q(s',a') - Q(s,a)\big]$$

The bracket is the **temporal-difference error**: how much the step differed from what was expected.

## Learn the grid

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

rng = np.random.default_rng(0)
Q = {s: {a: 0.0 for a in A} for s in STATES}
lengths = []
for episode in range(2000):
    s, done, n = (2, 0), False, 0
    while not done and n < 200:
        a = A[rng.integers(4)] if rng.random() < 0.2 else max(A, key=Q[s].get)
        s2, r, done = step(s, a)
        target = r + (0 if done else 0.95 * max(Q[s2].values()))
        Q[s][a] += 0.2 * (target - Q[s][a])
        s, n = s2, n + 1
    lengths.append(n)

print("steps per episode: first 20", np.mean(lengths[:20]), " last 200", np.mean(lengths[-200:]))
show({s: f"{max(Q[s].values()):+.2f}" for s in STATES})
show({s: f"   {max(A, key=Q[s].get)}" for s in STATES})
```

```output
steps per episode: first 20 11.65  last 200 6.15
+0.82  +0.91  +1.00     G
+0.74    ##  +0.91     P
+0.67  +0.74  +0.82  +0.74
   →     →     →     G
   ↑    ##     ↑     P
   →     →     ↑     ←
```

```bench
id: q-learning
title: Learn from experience
fallback: Run episodes and watch the table of values and the best actions form.
```

## Reading the run

Episodes shorten from 11.65 steps to 6.15 as the estimates improve. The learned values match those from value iteration on the same grid, although Q-learning was never told how moves work. It learned them by trying.

## How the reward travels back

Follow one fixed route to the goal five times over, updating as we go. The columns are the five moves, from the start to the step into the goal.

```python
path = [((2, 0), "↑"), ((1, 0), "↑"), ((0, 0), "→"), ((0, 1), "→"), ((0, 2), "→")]
table = {s: {a: 0.0 for a in A} for s in STATES}
for episode in range(1, 6):
    for s, a in path:
        s2, r, done = step(s, a)
        target = r + (0 if done else 0.95 * max(table[s2].values()))
        table[s][a] += 0.2 * (target - table[s][a])
    print(f"after run {episode}:", "  ".join(f"{table[s][a]:+.3f}" for s, a in path))
```

```output
after run 1: -0.008  -0.008  -0.008  -0.008  +0.200
after run 2: -0.014  -0.014  -0.014  +0.024  +0.360
after run 3: -0.020  -0.020  -0.015  +0.079  +0.488
after run 4: -0.024  -0.024  -0.005  +0.148  +0.590
after run 5: -0.027  -0.027  +0.016  +0.223  +0.672
```

On the first run only the last move learns anything about the goal; the others learn only the small step cost. Each later run passes the good news back one move further, because each target looks just one step ahead. In large problems this is slow, and it is why methods that replay stored experience, or look several steps ahead, help.

## What exploring buys

```python
pays = {"near door": 0.1, "far door": 1.0}          # one choice, repeated

for explore in (0.0, 0.1):
    r_ = np.random.default_rng(0)
    value = {a: 0.0 for a in pays}
    count = {a: 0 for a in pays}
    for _ in range(500):
        a = list(pays)[r_.integers(2)] if r_.random() < explore else max(value, key=value.get)
        value[a] += 0.2 * (pays[a] - value[a])
        count[a] += 1
    print(f"explore {explore}: chosen {count}")
```

```output
explore 0.0: chosen {'near door': 500, 'far door': 0}
explore 0.1: chosen {'near door': 32, 'far door': 468}
```

With no exploration, the agent tries the near door first, finds it pays something, and from then on it looks better than a door still valued at 0. It never learns that the other pays ten times more. One random choice in ten is enough to find out. On the grid above this trap is hidden, because the step cost makes a tried action turn negative and pushes the agent to try others.

## Off-policy

The target uses the best next action even when the agent explored. So it can learn the best policy while behaving differently. **SARSA** uses the action actually taken, and learns the value of behaving as it does.

## Larger problems

Replace the table with a network: **DQN** learned Atari games from pixels (Mnih and others, [2015](https://doi.org/10.1038/nature14236)), using a memory of past steps and a slowly updated target to keep training stable.

## Practise

<details><summary>What if ε = 0 from the start?</summary>
The agent may never try the actions that would reveal a better route.
</details>

## Key terms

* **Temporal-difference error:** the surprise in one step.
* **Off-policy:** learning about a policy other than the one acting.
