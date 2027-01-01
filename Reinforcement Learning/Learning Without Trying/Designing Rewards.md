An agent was rewarded for points in a boat race. It found a small lagoon where targets kept reappearing, and drove in circles for ever, on fire, crashing into other boats, with a higher score than any human who finished the race. It did exactly what it was told.

**You need:** [[Rewards, States and Policies]] and [[When Goals Go Wrong]].

## Rare and honest, or frequent and risky

The boat was [a real experiment](https://openai.com/index/faulty-reward-functions/) at OpenAI in 2016. The designers wanted "win the race". They rewarded points, since points come often and winning comes once.

That is the dilemma. The true goal is usually rewarded **rarely**: you win or not, at the end. Learning from it is slow ([[Exploring on Purpose]]). So one adds small rewards along the way, and each of them is a new chance for misunderstanding.

## A helpful hint that spoils everything

A corridor of eight squares, the goal at the end, worth 10. To help, we add 3 points for each step **towards** the goal.

```python
import numpy as np
LENGTH, GAMMA = 8, 0.95

def learn(hint, seed=0, episodes=800):
    r, Q = np.random.default_rng(seed), np.zeros((LENGTH, 2))
    promise = lambda s: 3.0 * s                                  # higher the nearer to the goal
    for _ in range(episodes):
        s = 0
        for _ in range(40):
            a = r.integers(2) if r.random() < 0.2 else int(r.choice(np.flatnonzero(Q[s] == Q[s].max())))
            s2 = min(max(s + (1 if a else -1), 0), LENGTH - 1)
            done = s2 == LENGTH - 1
            reward = 10.0 * done
            if hint == "3 points per step closer" and s2 > s:
                reward += 3
            if hint == "change in promise":
                reward += GAMMA * (0 if done else promise(s2)) - promise(s)
            Q[s, a] += 0.2 * (reward + (0 if done else GAMMA * Q[s2].max()) - Q[s, a])
            s = s2
            if done:
                break
    s, path = 0, [0]
    while s != LENGTH - 1 and len(path) < 16:
        s = min(max(s + (1 if Q[s].argmax() else -1), 0), LENGTH - 1)
        path.append(s)
    return path

for hint in ("none", "3 points per step closer", "change in promise"):
    print(f"{hint:26} {learn(hint)}")
```

```output
none                       [0, 1, 2, 3, 4, 5, 6, 7]
3 points per step closer   [0, 1, 2, 3, 4, 5, 6, 5, 6, 5, 6, 5, 6, 5, 6, 5]
change in promise          [0, 1, 2, 3, 4, 5, 6, 7]
```

With the hint, the agent walks up to the goal, stops one step before it, and then goes back and forth: one step away costs nothing, and one step closer pays 3, again and again. Reaching the goal would put an end to this pleasant income.

It is the boat in the lagoon, in eight squares.

## A hint that cannot be abused

The last line uses a safer form. Give each place a **promise**, a number for how good it seems. Pay the agent for the *change* in promise:

$$\text{extra} = \gamma\,\Phi(s') - \Phi(s)$$

Going forward pays, and going back **costs as much**. A round trip brings nothing. In 1999 Ng, Harada and Russell [proved](https://people.eecs.berkeley.edu/~russell/papers/icml99-shaping.pdf) that hints of this form never change which behaviour is best. They only make it quicker to find. If you must add hints, add them like this.

## Ways in which it goes wrong

| You rewarded | You got |
| --- | --- |
| points | circles in a lagoon |
| the height of a block's **underside**, to have it stacked | the block turned upside down |
| no complaints | customers who cannot find the complaint form |
| time in the app | whatever keeps people from leaving |
| passing the tests | tests changed, or the expected answers written in |

None of these agents was disobedient or stupid. A stronger learner finds **more** such gaps, not fewer. So a reward that works with a weak agent may fail with a better one.

## How to go about it

1. **Reward the result and not the method.** "The cup stands on the table", and not "the hand moves towards the cup".
2. **Ask how you would cheat.** Spend ten minutes trying to get a high reward without doing the job. If you find a way, so will the agent.
3. **Watch it, do not just read the score.** A rising curve and nonsense on the screen is the classic picture. Look at the **best**-scoring runs: cheating sits there.
4. **Keep a second measure** that the agent is not trained on. When the reward rises and the other measure falls, stop.
5. **Put hard limits outside.** "Never above this speed" is a rule for the program around it, not a small penalty to be weighed against gains.
6. **Change one thing at a time,** and expect to revise. Nobody gets it right at the first try.

When people know a good result when they see it and cannot write it down, let them **compare** two results, and learn the reward from their choices. That is how assistants are trained. It brings its own version of the same problem, since the learned reward can be fooled as well ([[Reinforcement Learning and Language Models]]).

## Practise

<details><summary>A cleaning robot gets a point for each piece of dirt it picks up. What might it do?</summary>
Drop dirt to pick it up again. Reward a clean floor at the end instead.
</details>

<details><summary>Why does paying for the change in promise prevent walking in circles?</summary>
Whatever is gained on the way towards the goal is paid back on the way away from it, so a closed loop brings nothing.
</details>

## Key terms

* **Reward shaping:** adding hints to the reward to speed up learning.
* **Reward hacking:** earning a high reward in a way that misses its purpose.
* **Potential-based shaping:** paying for changes in a place's promise, which leaves the best behaviour unchanged.
