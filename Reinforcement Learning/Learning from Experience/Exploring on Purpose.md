Most learners explore by now and then doing something random. In a small world that is enough. Where the prize lies at the end of a long, exact sequence of steps, chance will not find it before the sun burns out.

**You need:** [[Bandits and Exploration]] and [[Q-Learning]].

## A corridor that sends you back

Stand at one end of a corridor. Step right and you move on. Step left and you are **back at the start**. The prize is at the far end, and nothing before it tells you that you are on the right way.

A random walker needs to choose right every time. For a corridor of 15, that is a chance of 1 in 2¹⁵, about 1 in 33,000.

Now a tiny change: begin by assuming that **everything unknown is wonderful**.

```python
import numpy as np

def tries_to_find(length, start_value, slip, seed, give_up=2000):
    r, Q = np.random.default_rng(seed), np.full((length, 2), float(start_value))
    for attempt in range(1, give_up + 1):
        s = 0
        for _ in range(length):
            a = r.integers(2) if r.random() < slip else r.choice(np.flatnonzero(Q[s] == Q[s].max()))
            s2 = s + 1 if a == 1 else 0
            if s2 == length:
                return attempt                                         # the prize
            Q[s, a] += 0.5 * (0.95 * Q[s2].max() - Q[s, a])            # no reward so far
            s = s2
    return give_up

print("corridor   random steps   optimistic")
for length in (5, 10, 15):
    chance = np.median([tries_to_find(length, 0, 0.1, s) for s in range(7)])
    hopeful = np.median([tries_to_find(length, 1, 0.0, s) for s in range(7)])
    print(f"{length:8} {chance:14.0f}{'+' if chance == 2000 else ' '} {hopeful:11.0f}")
```

```output
corridor   random steps   optimistic
       5             53            8
      10            428            9
      15           2000+          22
```

The optimist makes no random moves at all. It goes wherever it has the highest hopes. Each place it visits disappoints it a little, so its hopes there sink, and the places it has **not** tried look better by comparison. It is driven to the edge of what it knows, again and again. The walk to the end takes a couple of dozen attempts, where the random one was given 2,000 and failed.

## The principle

It is called **optimism in the face of uncertainty**. If you turn out to be right, good. If not, you have learned something. Either way you will not waste time on what you already know to be dull.

The bonus can also be explicit: add to each action's value something that shrinks with each visit, such as 1/√(number of visits).

## When nothing is seen twice

On a screen with a million pixels, no picture ever appears twice, and a count of visits is always 1. So we need a **feeling** of novelty instead of a count.

* **Prediction error as curiosity.** Train a network to predict something about each situation. Where it has been often, it predicts well; in new places, badly. Use its error as the bonus.
* **Return, then explore.** Remember interesting places, go straight back to one, and explore **from there**. [Go-Explore](https://arxiv.org/abs/1901.10995) (2019) solved *Montezuma's Revenge* this way, a video game whose first reward needs a long exact sequence, and at which earlier methods had scored next to nothing.

## The noisy television

Curiosity has a famous weakness. Put a television showing random static in the maze. It can never be predicted, so it is for ever surprising, and the curious agent sits down in front of it and stays.

What we want is not "I cannot predict this" but "I am still **getting better** at predicting this". The second is harder to measure. A common remedy is to let the curiosity network look at things that do not depend on chance.

## Exploring where it matters

In a simulator, explore as boldly as you like. In a hospital or a shop, each experiment happens to someone. There, limit trials to options that experts think reasonable, set hard bounds in code, and begin with a small share of the cases. Sometimes the right amount of exploration is none, and you learn from records instead ([[Offline Reinforcement Learning]]).

## Practise

<details><summary>Why does the optimist not need random steps?</summary>
Untried actions still have their high starting value. As tried ones sink, the untried ones become the best by comparison.
</details>

<details><summary>An agent rewarded for novelty plays a game badly but visits every room. What has gone wrong?</summary>
Possibly nothing, early on. Later, the bonus should fade so that the real reward decides. If it does not, the agent is solving a different problem from yours.
</details>

## Key terms

* **Optimistic initialisation:** starting with values that are too high, so that everything gets tried.
* **Intrinsic reward:** a bonus for novelty or learning, added to the real reward.
