Left or right is a choice between two. How far to turn the wheel is a choice among endlessly many. You cannot try them all and take the best. You need a policy that **outputs a number**, and a way of improving that number.

**You need:** [[Actor-Critic Methods]] and [[Continuous Distributions]].

## A number with some doubt

Let the policy give two values: a centre, and a spread. The action is drawn from a bell curve with them. The centre is its best idea at the moment, and the spread is how much it still experiments.

Learning then has a natural form. If an action somewhat to the right of the centre turned out **better than usual**, move the centre to the right. If good actions tend to lie far out, widen the spread; if they lie close in, narrow it.

```python
import numpy as np

def learn(start_spread, smallest, seed=0, rounds=400):
    r, centre, log_spread = np.random.default_rng(seed), 0.0, np.log(start_spread)
    history = []
    for t in range(1, rounds + 1):
        spread = max(np.exp(log_spread), smallest)
        a = r.normal(centre, spread, 16)                                # try 16 actions
        reward = np.exp(-(a - 1) ** 2 * 2) + 2 * np.exp(-(a - 4) ** 2 * 2)     # a low hill at 1, a higher one at 4
        better = (reward - reward.mean()) / (reward.std() + 1e-8)
        z = (a - centre) / spread
        centre += 0.1 * spread * np.mean(better * z)
        log_spread += 0.05 * np.mean(better * (z ** 2 - 1))
        if t in (1, 50, 400):
            history.append(f"{t}: {centre:.2f} ± {max(np.exp(log_spread), smallest):.2f}")
    return "   ".join(history)

print("starts narrow (0.3):", learn(0.3, 0.05))
print("starts wide (3.0):  ", learn(3.0, 0.05))
```

```output
starts narrow (0.3): 1: 0.02 ± 0.30   50: 1.00 ± 0.08   400: 1.00 ± 0.05
starts wide (3.0):   1: 0.16 ± 3.00   50: 3.30 ± 1.33   400: 4.00 ± 0.05
```

The best action is 4. The learner that starts narrow finds the low hill at 1, is pleased, narrows its search and stays there for good. The one that starts wide feels the higher hill and ends on it.

So the spread is not a detail. It **is** the exploration. When it has shrunk, learning has stopped, whatever the curve says.

## Keep your options open

[Soft actor-critic](https://arxiv.org/abs/1801.01290) (2018) builds this into the goal. It maximises reward **plus** a bonus for staying undecided. The policy becomes certain only where certainty pays, and if two ways are equally good it keeps both. It is a favourite for robots, because it is steady and not very sensitive to its settings.

It also keeps a replay memory. So it learns from each experience many times and needs far less of it than PPO.

## The other road: follow the slope

A critic Q(s, a) that takes the action as an input is a network, and networks have slopes. So ask it: *in which direction should I change this action to get more?* Then adjust the actor that way. No drawing of random actions is needed to learn, and noise is added only to explore. This is DDPG ([2015](https://arxiv.org/abs/1509.02971)) and its sturdier successors.

The danger is clear. The actor searches for whatever the critic likes, **including its mistakes**. Hence two critics, and the lower opinion of the two ([[The Trouble with Max]]).

## Choosing

| Situation | Try first |
| --- | --- |
| fast simulator, many copies at once | [[Proximal Policy Optimisation]] |
| experience is slow or expensive | soft actor-critic |
| a handful of sensible settings | make them separate choices and use [[Deep Q-Networks]] |

Do not dismiss the last. Five steering angles are often plenty.

## Practical points

* **Limits.** A bell curve has no ends, and a motor has. Squash the output into the allowed range, and take the squashing into account in the probabilities. Simply cutting it off teaches the policy to lean against the wall.
* **Same scale.** Let the policy output numbers between −1 and 1, and convert to volts or degrees outside it.
* **Jerky motion.** Learned policies like to switch between extremes, which wears out machines. Charge a small price for sudden changes.
* **Hard limits belong outside,** in plain code that the policy cannot override.

## Practise

<details><summary>Why did the narrow learner never find the better hill?</summary>
Its experiments all fell close to where it was. None came near 4, so nothing told it that there was something better.
</details>

<details><summary>After an hour the spread is nearly zero and the result is mediocre. What would you change?</summary>
Start wider, or reward indecision so that the spread shrinks more slowly. The policy settled before it had looked around.
</details>

## Key terms

* **Gaussian policy:** a policy that gives a centre and a spread, and draws the action from that bell curve.
* **Maximum-entropy learning:** seeking reward while staying as undecided as the task allows.
