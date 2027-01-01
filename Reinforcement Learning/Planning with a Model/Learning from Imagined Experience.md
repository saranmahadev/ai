Q-learning uses each experience once and throws it away. But that experience also taught you something about **how the world works**: this action, here, leads there. Keep that, and you can practise in your head between real steps.

**You need:** [[Q-Learning]] and [[Temporal-Difference Learning]].

## Practise while you wait

The idea is called **Dyna** (Sutton, [1991](https://doi.org/10.1145/122344.122377)). After each real step:

1. learn from it, as usual;
2. **remember** it: "from this square, going up leads to that square and pays nothing";
3. pick a few remembered steps at random, and learn from them again as if they had just happened.

Step 3 costs computing and no real experience.

```python
import numpy as np
ROWS, COLS, GOAL = 6, 9, (0, 8)
WALLS = {(1, 2), (2, 2), (3, 2), (4, 5), (0, 7), (1, 7), (2, 7)}
MOVES = [(-1, 0), (0, 1), (1, 0), (0, -1)]

def step(s, a):
    t = s[0] + MOVES[a][0], s[1] + MOVES[a][1]
    if not (0 <= t[0] < ROWS and 0 <= t[1] < COLS) or t in WALLS:
        t = s
    return t, float(t == GOAL)

def run(imagined, seed, episodes=10):
    r, Q, model, lengths = np.random.default_rng(seed), np.zeros((ROWS, COLS, 4)), {}, []
    def learn(s, a, t, reward):
        Q[s][a] += 0.1 * (reward + 0.95 * Q[t].max() * (t != GOAL) - Q[s][a])
    for _ in range(episodes):
        s, n = (2, 0), 0
        while s != GOAL:
            a = r.integers(4) if r.random() < 0.1 else r.choice(np.flatnonzero(Q[s] == Q[s].max()))
            t, reward = step(s, a)
            learn(s, a, t, reward)
            model[s, a] = t, reward                               # remember what happened
            known = list(model)
            for _ in range(imagined):
                old = known[r.integers(len(known))]
                learn(*old, *model[old])                          # go through it again
            s, n = t, n + 1
        lengths.append(n)
    return lengths

print("steps to the goal in attempt        1     2     3     5    10   (14 is the shortest)")
for imagined in (0, 5, 30):
    mean = np.mean([run(imagined, seed) for seed in range(5)], axis=0)
    print(f"{imagined:2} imagined steps per real step " + "".join(f"{mean[i - 1]:6.0f}" for i in (1, 2, 3, 5, 10)))
```

```output
steps to the goal in attempt        1     2     3     5    10   (14 is the shortest)
 0 imagined steps per real step    693  1049   258   251   230
 5 imagined steps per real step    345   135    63    26    18
30 imagined steps per real step    754    49    21    17    18
```

The first attempt is a blind stumble for everybody. What differs is what comes next. With 30 imagined steps for each real one, the agent goes nearly straight to the goal by its third attempt. Without any, it is still stumbling at the tenth.

Why so large a difference? When the goal is found for the first time, plain learning updates **one** square, the last. In imagination, that news is passed back from square to square, all the way to the start, before the next attempt begins.

## Replay by another name

If this reminds you of the memory in [[Deep Q-Networks]], it should. Replaying stored steps and imagining them from a perfect memory are the same thing. A model goes further: it can answer about actions **never tried** at that place, if it has learned the general rule.

## When the world changes

Close the path the agent knows, and its memory still says that it is open. It will imagine success on a road that no longer exists. It notices only by walking there.

Worse is when a shorter path **opens**. The agent is satisfied with the one it knows and never looks. A remedy is a small bonus for things not tried for a long time.

A model is a belief about the world and not the world. That is harmless in a fixed maze, and is the central problem for learned ones ([[World Models]]).

## When it pays

* Real steps are **expensive**: robots, patients, customers.
* Computing is cheap in comparison.
* The world is regular enough to be predicted.

With a simulator that runs a million steps a second, it is often simpler to gather more real experience.

## Practise

<details><summary>Why does imagination help so much after the goal is first reached, and hardly before?</summary>
Before that, no remembered step has any reward, so replaying them only copies zeros.
</details>

<details><summary>What is the difference between a replay memory and a model?</summary>
A memory can only repeat what happened. A model can also predict what would happen after actions that were not tried.
</details>

## Key terms

* **Dyna:** mixing learning from real steps with learning from remembered or imagined ones.
* **Model:** here, a rule that predicts the next situation and reward.
