Two ways home: a short path along a cliff edge, and a longer one inland. If you never slip, take the edge. You do sometimes slip. Whether a learner takes that into account depends on **one word** in its update rule.

**You need:** [[Q-Learning]] and [[Temporal-Difference Learning]].

## What comes next: the best, or what I will do?

Both rules learn how good each action is, from the value of the situation it leads to. They differ in **which** value:

* **Q-learning** uses the value of the *best* next action, `max`. It asks: how good is this if I play perfectly from here?
* **SARSA** uses the value of the action it is *really about to take*, including the random ones it takes to explore. It asks: how good is this, given how I actually behave?

The name lists what it needs: state, action, reward, next state, next action.

## Along the cliff

The grid has 4 rows and 12 columns. Start at bottom left, goal at bottom right, and the bottom squares in between are the cliff. Each step costs 1. Falling costs 100 and puts you back at the start. Both learners take a random step one time in ten.

```python
import numpy as np
ROWS, COLS, START, GOAL = 4, 12, (3, 0), (3, 11)
MOVES = [(-1, 0), (0, 1), (1, 0), (0, -1)]

def step(s, a):
    y = min(max(s[0] + MOVES[a][0], 0), ROWS - 1)
    x = min(max(s[1] + MOVES[a][1], 0), COLS - 1)
    if y == 3 and 0 < x < 11:
        return START, -100, False                          # over the edge
    return (y, x), -1, (y, x) == GOAL

def learn(rule, seed, episodes=500, alpha=0.5, slip=0.1):
    r, Q, totals = np.random.default_rng(seed), np.zeros((ROWS, COLS, 4)), []
    def choose(s):
        return r.integers(4) if r.random() < slip else r.choice(np.flatnonzero(Q[s] == Q[s].max()))
    for _ in range(episodes):
        s, a, total, done = START, choose(START), 0, False
        while not done:
            s2, reward, done = step(s, a)
            a2 = choose(s2)
            ahead = 0 if done else Q[s2][a2] if rule == "SARSA" else Q[s2].max()      # the one difference
            Q[s][a] += alpha * (reward + ahead - Q[s][a])
            s, a, total = s2, a2, total + reward
        totals.append(total)
    return Q, np.mean(totals[-100:])

def best_path(Q):
    s, path = START, [START]
    while s != GOAL and len(path) < 30:
        s, _, _ = step(s, int(Q[s].argmax()))
        path.append(s)
    return path

for rule in ("Q-learning", "SARSA"):
    runs = [learn(rule, seed) for seed in range(5)]
    path = best_path(runs[0][0])
    print(f"{rule}: path of {len(path) - 1} steps, average reward while learning {np.mean([t for _, t in runs]):.0f}")
    for y in range(ROWS):
        print("   " + " ".join("S" if (y, x) == START else "G" if (y, x) == GOAL else "o" if (y, x) in path else "#" if y == 3 else "." for x in range(COLS)))
```

```output
Q-learning: path of 13 steps, average reward while learning -54
   . . . . . . . . . . . .
   . . . . . . . . . . . .
   o o o o o o o o o o o o
   S # # # # # # # # # # G
SARSA: path of 17 steps, average reward while learning -28
   o o o o o o o o o o o .
   o . . . . . . . . . o o
   o . . . . . . . . . . o
   S # # # # # # # # # # G
```

Q-learning finds the shortest path, right along the edge. And it **earns less** while learning, because one step in ten is random and now and then that step goes over.

SARSA walks inland. Its values include its own clumsiness: near the edge, things have gone badly for it.

## Which is right?

Both, for different questions.

* Will the randomness be switched off when the learner is put to use? Then Q-learning has learned the better path.
* Will the robot go on exploring, or is it clumsy anyway? Then SARSA's path is the better one **for it**.

In ordinary life we are all SARSA near a cliff.

## On-policy and off-policy

This difference has names you will meet constantly.

* **On-policy** (SARSA): learn about the behaviour you are using.
* **Off-policy** (Q-learning): behave in one way and learn about another.

Off-policy learning is more flexible. It can learn from old experience, from another player, or from a person's recordings, since the data need not come from the behaviour being learned. That makes [[Deep Q-Networks]] and [[Offline Reinforcement Learning]] possible. It is also where the instabilities come from, as we will see in [[From Tables to Networks]].

If the amount of exploration is slowly reduced to nothing, the two end up in the same place.

## Practise

<details><summary>With no random steps at all, would the two paths differ?</summary>
No. The action SARSA is about to take would then always be the best one, so both use the same value.
</details>

<details><summary>You have logs of a human operator and want to learn a better way than theirs. Which kind of method do you need?</summary>
Off-policy. The data shows their behaviour, and you want to learn about a different one.
</details>

## Key terms

* **SARSA:** learning action values from the next action actually taken.
* **On-policy / off-policy:** learning about the behaviour that produces the data, or about another.
