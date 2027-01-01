In 2013 a program learned to play Atari games from the pixels on the screen, with the same settings for every game. It was Q-learning with a neural network, which everyone knew to be unstable, plus two simple devices that made it behave.

**You need:** [[From Tables to Networks]] and [[Stochastic Gradient Descent]].

## Device one: a memory

An agent's experience comes as a film. Each moment is nearly the same as the one before. Train on it as it comes, and the network sees a thousand similar pictures in a row, bends itself to fit them, and forgets the rest.

So store each step (situation, action, reward, next situation) in a large **replay memory**, and train on a **random handful** from it.

* The handful is varied, as gradient descent likes it ([[Stochastic Gradient Descent]]).
* Each experience is used many times. In the real world, experience is the expensive part.

It works only because Q-learning is off-policy: the stored steps were taken by earlier versions of the agent.

## Device two: a frozen copy

The target is r + γ max Q(s′, ·), and Q is the very network we are changing. It is like measuring a table with a ruler that stretches.

So keep a **copy** of the network to compute the targets, and leave it unchanged for, say, a few hundred steps. Then refresh it, and freeze it again. Between refreshes the problem is ordinary supervised learning with fixed answers.

## On a balancing pole

A pole stands on a cart. Push the cart left or right, 50 times a second, and keep the pole up. Each step survived pays 1, and 200 steps is a full score. We write the physics, a small network and the learner, and compare the frozen copy with none.

```python
import numpy as np

def physics(s, push_right):
    x, v, angle, spin = s
    force, c, sn = (10.0 if push_right else -10.0), np.cos(s[2]), np.sin(s[2])
    t = (force + 0.05 * spin ** 2 * sn) / 1.1
    spin_up = (9.8 * sn - c * t) / (0.5 * (4 / 3 - 0.1 * c * c / 1.1))
    s = s + 0.02 * np.array([v, t - 0.05 * spin_up * c / 1.1, spin, spin_up])
    return s, abs(s[0]) > 2.4 or abs(s[2]) > 0.21

class Net:
    def __init__(self, sizes, r):
        self.p = [q for a, b in zip(sizes, sizes[1:]) for q in (r.normal(0, np.sqrt(2 / a), (a, b)), np.zeros(b))]
        self.p[-2] *= 0.01
        self.m, self.v, self.t = [0 * q for q in self.p], [0 * q for q in self.p], 0

    def forward(self, x, p=None):
        p = p or self.p
        self.h = [x]
        for i in range(0, len(p), 2):
            z = self.h[-1] @ p[i] + p[i + 1]
            self.h.append(np.tanh(z) if i < len(p) - 2 else z)
        return self.h[-1]

    def backward(self, d, lr=1e-3):                              # one Adam step for output gradient d
        self.t += 1
        for i in range(len(self.p) - 2, -1, -2):
            grads, d = (self.h[i // 2].T @ d, d.sum(0)), d @ self.p[i].T
            if i:
                d = d * (1 - self.h[i // 2] ** 2)
            for k, g in zip((i, i + 1), grads):
                self.m[k] = 0.9 * self.m[k] + 0.1 * g
                self.v[k] = 0.999 * self.v[k] + 0.001 * g * g
                self.p[k] -= lr * self.m[k] / (1 - 0.9 ** self.t) / (np.sqrt(self.v[k] / (1 - 0.999 ** self.t)) + 1e-8)

def learn(seed, frozen_copy, episodes=160):
    r = np.random.default_rng(seed)
    q = Net([4, 64, 64, 2], r)
    copy, memory, lengths, steps = [p.copy() for p in q.p], [], [], 0
    scale = np.array([1, 1, 5, 1.0])
    for _ in range(episodes):
        s, n, fell = r.uniform(-0.05, 0.05, 4), 0, False
        while not fell and n < 200:
            explore = max(0.05, 1 - steps / 3000)
            a = r.integers(2) if r.random() < explore else int(q.forward((s * scale)[None])[0].argmax())
            s2, fell = physics(s, a)
            memory.append(np.r_[s * scale, a, s2 * scale, fell])
            s, n, steps = s2, n + 1, steps + 1
            if len(memory) > 200 and steps % 2 == 0:                     # learn at every second step
                batch = np.array([memory[i] for i in r.integers(0, len(memory), 64)])        # a random handful
                x, act, x2, end = batch[:, :4], batch[:, 4].astype(int), batch[:, 5:9], batch[:, 9]
                best_next = q.forward(x2, copy if frozen_copy else None).max(1)
                target = 1 + 0.98 * best_next * (1 - end)
                out = q.forward(x)
                d = np.zeros_like(out)
                d[range(64), act] = np.clip(out[range(64), act] - target, -1, 1) / 64
                q.backward(d)
                if steps % 250 == 0:
                    copy = [p.copy() for p in q.p]
        lengths.append(n)
    return lengths

print("average steps survived, in blocks of 40 attempts")
for name, frozen in (("with a frozen copy", True), ("without", False)):
    for seed in (0, 1):
        lengths = learn(seed, frozen)
        print(f"{name:19} run {seed + 1}: " + "  ".join(f"{np.mean(lengths[i:i + 40]):4.0f}" for i in range(0, 160, 40)))
```

```output
average steps survived, in blocks of 40 attempts
with a frozen copy  run 1:   24    97   178   163
with a frozen copy  run 2:   24    99   175   191
without             run 1:   23    23   166   175
without             run 2:   23    16    12   157
```

Nobody told it anything about poles. It learned from "you are still up" and "you have fallen".

Be careful with the comparison. Both versions learn. In these runs the one with the frozen copy gets there much sooner, and by the end the two are close. Two runs each are too few to prove anything, and on a problem as easy as this the devices are not essential. On large ones, the [full paper](https://doi.org/10.1038/nature14236) (2015) tested them game by game, and scores fell badly when either was removed.

## What it still cannot do

* **Only a few separate actions.** It takes the maximum over all of them. For steering angles and joint forces, see [[Continuous Actions]].
* **Hungry for experience.** The 2015 version used 200 million frames per game, over a month of play without a break.
* **Poor at far-off rewards** ([[Exploring on Purpose]]).

Later work added one improvement after another, and [Rainbow](https://arxiv.org/abs/1710.02298) (2017) put six of them together. The next lesson covers one of them.

## If yours does not learn

Check in this order: the **end** of an episode must cut off the future (the `1 - end` above; forgetting it is the commonest bug); inputs on a similar scale; a memory large enough to hold varied experience; and exploration that fades slowly. Then plot the average predicted value against what is actually earned.

## Practise

<details><summary>Why can SARSA not use a replay memory as it stands?</summary>
It learns about the behaviour that made the data. Old steps were made by an older behaviour, so their "next action" is no longer what the agent would do.
</details>

<details><summary>What goes wrong if the copy is refreshed at every step, and what if it hardly ever is?</summary>
Every step: the targets move with the network again. Hardly ever: the targets are stable and badly out of date, so learning is slow.
</details>

## Key terms

* **Experience replay:** storing steps and training on random samples of them.
* **Target network:** a copy of the network, kept fixed for a while, that supplies the targets.
