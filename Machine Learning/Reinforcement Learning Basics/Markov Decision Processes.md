A **Markov decision process** (MDP) is the formal statement of a reinforcement learning problem: states, actions, transition probabilities, rewards and a discount.

**You need:** [[Rewards, States and Policies]] and [[Probability Rules]].

## The definition

An MDP is (S, A, P, R, γ). P(s′ | s, a) gives the chance of each next state and R the reward. The **Markov property**: the next state depends only on the present state and action, not on how you got there.

If that fails, the state is missing information. A single video frame does not show velocity; two frames do. When the true state cannot be seen, the problem is **partially observable**.

## The Bellman expectation equation

For a policy π, the value of a state is the expected return from it:

$$V^\pi(s) = \sum_a \pi(a|s)\sum_{s'} P(s'|s,a)\,\big[r(s,a,s') + \gamma V^\pi(s')\big]$$

One linear equation per state, so for a small world we can solve them all at once: V = r_π + γP_πV.

## What the equation says

The value of where you are is what you expect to get next plus the value of where you expect to land. Every state's value is defined in terms of its neighbours', which is why they can be solved together.

## Slippery floor

Now a move goes as intended with probability 0.8 and slips sideways otherwise.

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

SIDE = {"↑": "←→", "↓": "←→", "←": "↑↓", "→": "↑↓"}

def outcomes(s, a):
    for actual, p in ((a, 0.8), (SIDE[a][0], 0.1), (SIDE[a][1], 0.1)):
        yield (p, *step(s, actual))

def evaluate(policy, gamma=0.95):
    live = [s for s in STATES if s not in (GOAL, PIT)]
    index = {s: i for i, s in enumerate(live)}
    P, r = np.zeros((len(live), len(live))), np.zeros(len(live))
    for s in live:
        for a, pa in policy(s).items():
            for p, s2, reward, done in outcomes(s, a):
                r[index[s]] += pa * p * reward
                if not done:
                    P[index[s], index[s2]] += pa * p
    V = np.linalg.solve(np.eye(len(live)) - gamma * P, r)
    return {s: f"{V[i]:+.2f}" for s, i in index.items()}

print("random policy")
show(evaluate(lambda s: {a: 0.25 for a in A}))
print("always go right")
show(evaluate(lambda s: {"→": 1.0}))
```

```output
random policy
-0.47  -0.28  +0.02     G
-0.58    ##  -0.59     P
-0.66  -0.70  -0.72  -0.86
always go right
+0.50  +0.69  +0.79     G
-0.30    ##  -0.82     P
-0.84  -0.91  -0.92  -0.94
```

## Reading the two policies

Always going right is far better than wandering near the goal (+0.79 against +0.02 beside it), but in the lower rows it is worse: the agent pushes into walls and slips until the step costs pile up.

## Optimal values

Among all policies there is a best value V*, and it satisfies the **Bellman optimality equation**, with a maximum in place of the average:

$$V^*(s) = \max_a \sum_{s'} P(s'|s,a)\,\big[r + \gamma V^*(s')\big]$$

The maximum makes it non-linear, so it is solved by iteration: [[Value Functions]].

## Practise

<details><summary>Is chess Markov if the state is the board only?</summary>
Not quite: castling rights and repetition depend on history, so they must be part of the state.
</details>

## Key terms

* **Transition probability:** the chance of each next state.
* **Markov property:** the present state is enough.
