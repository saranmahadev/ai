In ordinary learning, a step that is too large makes the next prediction bad. In reinforcement learning it makes the next **data** bad, because the agent gathers its own. One careless update can send it somewhere from which it never finds the way back. **PPO** is a simple rule for never going too far at once.

**You need:** [[Actor-Critic Methods]].

## The temptation

Gathering experience is expensive, so we would like to use each batch for **several** updates. But the batch was collected by the policy as it was. After the first update the policy is different, and the batch describes someone else's behaviour.

There is a correction. Weigh each action by the **ratio** of its probability now to its probability then:

$$\rho = \frac{\pi_{\text{now}}(a|s)}{\pi_{\text{then}}(a|s)}$$

If an action has become twice as likely, count it double. That is right on average, as long as the two policies stay similar. When they drift apart, ratios become 20 or 0.01, a few examples decide everything, and the estimate is worthless. And nothing in the calculation tells you to stop.

## The leash

PPO's answer is blunt. If an action was good, make it more likely, but **only until its ratio reaches 1.2**. From there on, more brings no further reward. The same in the other direction at 0.8.

$$\min\big(\rho A,\ \text{clip}(\rho,\ 0.8,\ 1.2)\,A\big)$$

A is the advantage. The `min` has a purpose. If an update has pushed an action the *wrong* way, the leash does not hold it there, and it can be corrected at once.

## With and without

The balancing pole again, with an actor and a critic. Each round gathers 2,000 steps and then goes over them ten times. The only difference between the two is the clipping.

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
    def __init__(self, outputs, r):
        self.p = [r.normal(0, 0.7, (4, 64)), np.zeros(64), r.normal(0, 0.002, (64, outputs)), np.zeros(outputs)]
        self.m, self.v, self.t = [0 * q for q in self.p], [0 * q for q in self.p], 0

    def forward(self, x):
        self.x, self.h = x, np.tanh(x @ self.p[0] + self.p[1])
        return self.h @ self.p[2] + self.p[3]

    def backward(self, d, lr=3e-3):
        self.t += 1
        back = d @ self.p[2].T * (1 - self.h ** 2)
        for k, g in enumerate((self.x.T @ back, back.sum(0), self.h.T @ d, d.sum(0))):
            self.m[k], self.v[k] = 0.9 * self.m[k] + 0.1 * g, 0.999 * self.v[k] + 0.001 * g * g
            self.p[k] -= lr * self.m[k] / (1 - 0.9 ** self.t) / (np.sqrt(self.v[k] / (1 - 0.999 ** self.t)) + 1e-8)

def softmax(z):
    e = np.exp(z - z.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True)

def train(clip, seed, rounds=15, steps=2000):
    r = np.random.default_rng(seed)
    actor, critic, scale, scores = Net(2, r), Net(1, r), np.array([1, 1, 5, 1.0]), []
    for _ in range(rounds):
        X, acts, over, lengths, n, s = np.zeros((steps, 4)), np.zeros(steps, int), np.zeros(steps, bool), [], 0, r.uniform(-0.05, 0.05, 4)
        for t in range(steps):
            X[t] = s * scale
            acts[t] = r.random() < softmax(actor.forward(X[t:t + 1]))[0, 1]
            s, fell = physics(s, acts[t])
            n += 1
            over[t] = fell or n == 200
            if over[t]:
                lengths.append(n); n, s = 0, r.uniform(-0.05, 0.05, 4)
        scores.append(np.mean(lengths))

        value, advantage, running = critic.forward(X)[:, 0], np.zeros(steps), 0.0
        for t in reversed(range(steps)):                                # advantages, mixing several steps (λ = 0.95)
            later = 0.0 if over[t] or t == steps - 1 else value[t + 1]
            running = 1 + 0.98 * later - value[t] + 0.98 * 0.95 * (0.0 if over[t] else running)
            advantage[t] = running
        returns, A = advantage + value, (advantage - advantage.mean()) / advantage.std()
        before = softmax(actor.forward(X))[range(steps), acts]

        for _ in range(10):                                             # ten passes over the same batch
            for rows in np.array_split(r.permutation(steps), 10):
                p = softmax(actor.forward(X[rows]))
                ratio = p[range(len(rows)), acts[rows]] / before[rows]
                push = A[rows] * ratio
                if clip:
                    push = push * ~(((ratio > 1.2) & (A[rows] > 0)) | ((ratio < 0.8) & (A[rows] < 0)))    # far enough
                d = p * push[:, None]
                d[range(len(rows)), acts[rows]] -= push
                actor.backward(d / len(rows))
                critic.backward(2 * (critic.forward(X[rows]) - returns[rows][:, None]) / len(rows))
    return scores

print("average steps survived after round      1    3    5    7   10   15")
for name, clip in (("clipped (PPO)", True), ("not clipped", False)):
    for seed in range(3):
        scores = train(clip, seed)
        print(f"{name:16} run {seed + 1}                " + "".join(f"{scores[i - 1]:5.0f}" for i in (1, 3, 5, 7, 10, 15)))
```

```output
average steps survived after round      1    3    5    7   10   15
clipped (PPO)    run 1                   22   69  194  195  197  200
clipped (PPO)    run 2                   24   58  181  200  196  200
clipped (PPO)    run 3                   21   93  177  200  200  200
not clipped      run 1                   22  200  144   92  200   44
not clipped      run 2                   24  165  153   57  200  130
not clipped      run 3                   21  200  151  200   92  168
```

The clipped version climbs in all three runs and stays up. Without clipping the same code, data and settings give a ride up and down. Each of those runs reaches the full 200 at some point, and none of them keeps it.

The clipped one is not the quicker at every point. What it buys is that progress, once made, is mostly **kept**.

## Why everyone uses it

Before PPO there was a method with the same aim and a proper guarantee, TRPO. It solves a small constrained problem at every step and is awkward to build. [PPO](https://arxiv.org/abs/1707.06347) (Schulman and others, 2017) gets most of the benefit with one `min` and a `clip`. It works with the same settings on very different problems. It trained robot hands, game-playing teams, and the first widely used chat models ([[Reinforcement Learning and Language Models]]).

## What to watch

* **How far the policy moves.** Measure the average change in probabilities (the KL divergence) at each round. Clipping removes the *reward* for going further, and does not strictly forbid it. If the change is large, stop the passes early.
* **The share of examples that are clipped.** Near zero: you could be bolder. More than a third: the learning rate or the number of passes is too high.
* **Small details.** A [well-known study](https://arxiv.org/abs/1709.06560) (2017) found that two programs for the "same" method gave quite different results. Scaling the advantages, as above, and the starting values of the last layer are such details. Use a tested library before writing your own.

## When not to use it

It throws each batch away after a few passes, so it needs a great deal of experience. With a fast simulator that is fine. With a real robot, prefer a method that keeps a memory ([[Continuous Actions]]).

## Practise

<details><summary>An action with positive advantage had probability 0.5 and now has 0.65. Does PPO push it further?</summary>
No. The ratio is 1.3, above 1.2, so there is nothing more to gain from it on this batch.
</details>

<details><summary>Why is a bad step more harmful here than in supervised learning?</summary>
The next data comes from the damaged policy. In supervised learning the data stays the same, and the next step can repair the harm.
</details>

## Key terms

* **Probability ratio:** how much more or less likely an action is now than when the data was gathered.
* **Clipping:** removing the incentive to move a probability beyond a set range.
