Was that a good move? You won, but you would have won anyway. To judge an action, compare what followed with what you **expected**. An actor-critic method has two parts: one acts, and the other supplies the expectation.

**You need:** [[Policy Gradients]] and [[Temporal-Difference Learning]].

## Credit in the wrong place

A policy gradient makes an action more likely in proportion to how well things went afterwards. In its plainest form, every action in an episode gets credit for the **whole** result. If the episode was good, the clumsy step in the middle is praised along with the rest. Averaged over enough episodes it comes out right. "Enough" can be very many.

Here is a job with ten steps. At each, a good choice earns 1 and a bad one 0, on top of a fixed pay of 2 and some luck. We estimate the direction of improvement from 20 episodes, in four ways, and do that 500 times.

```python
import numpy as np
r = np.random.default_rng(0)
STEPS = 10
expected = 2.5 * np.arange(STEPS, 0, -1)                  # what is usually still to come, at each step
expected_next = expected - 2.5

def direction(kind, episodes=20):
    total = 0.0
    for _ in range(episodes):
        good = (r.random(STEPS) < 0.5).astype(int)
        reward = 2 + good + r.normal(0, 1, STEPS)
        to_go = np.cumsum(reward[::-1])[::-1]             # from each step until the end
        credit = {"the whole result": reward.sum(),
                  "only what came after": to_go,
                  "… compared with the usual": to_go - expected,
                  "one step, then the critic": reward + expected_next - expected}[kind]
        total += np.mean((good - 0.5) * credit)           # push towards "good" if its credit was high
    return total / episodes

print(f"{'credit for each action':28} average   spread   wrong way")
for kind in ("the whole result", "only what came after", "… compared with the usual", "one step, then the critic"):
    d = np.array([direction(kind) for _ in range(500)])
    print(f"{kind:28} {d.mean():7.2f} {d.std():8.2f} {np.mean(d < 0):10.0%}")
```

```output
credit for each action       average   spread   wrong way
the whole result                0.25     0.88        41%
only what came after            0.25     0.57        33%
… compared with the usual       0.24     0.09         0%
one step, then the critic       0.25     0.03         0%
```

All four give the same answer **on average**, 0.25. That is the theory, and it is no comfort. With the plain method the spread is more than three times the signal, and **four times in ten the step goes the wrong way**.

Each line adds one idea:

1. An action cannot have caused what came before it. So count only what came after.
2. Subtract what is usual from here. What remains is the **advantage**: how much better than expected.
3. Look only one step ahead and let the estimate stand for the rest. Less luck enters.

The spread falls to about a thirtieth of what it was. The same learning needs several hundred times fewer episodes.

## The two parts

* The **actor** is the policy. It says how likely each action is.
* The **critic** estimates V(s), what is usual from here. It learns by temporal differences.

Each step: act; compute the surprise, r + γV(s′) − V(s); if it was good, make the action more likely; and correct the critic.

![The actor acts on the world, the world pays a reward, and the critic turns that into a surprise that teaches both.](_figures/actor-critic.svg)

Notice that the surprise does two jobs. It is the critic's error **and** the actor's lesson.

## A dial between them

The third and the fourth line differ in how far to trust the critic. Here the critic was perfect, since we worked it out by hand. A learned one is wrong, above all at the start, and then the fourth line leans on a bad opinion.

**Generalised advantage estimation** ([Schulman and others, 2015](https://arxiv.org/abs/1506.02438)) mixes one step, two steps, three and so on with a weight λ, as in [[Looking Several Steps Ahead]]. λ = 0 is the fourth line, λ = 1 the third, and 0.95 is the usual choice.

## Many workers

Experience from one agent comes as a film, each moment like the last. Instead of a replay memory, actor-critic methods run **many copies** of the world side by side, 8 or 64 or thousands, so that each batch is varied. [Mnih and others](https://arxiv.org/abs/1602.01783) (2016) showed how well this works. A fast simulator is therefore worth more than a clever algorithm.

## Where it goes wrong

* **The actor becomes certain too early.** If one action reaches 99%, the others are never tried again. A small reward for staying undecided (an **entropy** bonus) prevents it. Watch the entropy: if it drops to zero in the first minutes, learning is over.
* **A bad critic misleads the actor.** Check how well it predicts. If it explains nothing of the variation in results, look there first.
* **Steps that are too big.** One bad update can wreck the policy, and a wrecked policy gathers bad data. That is the subject of [[Proximal Policy Optimisation]].

## Practise

<details><summary>The critic says 10 from here. You act, get 1, and the critic says 12 for the new situation (γ = 1). What is the lesson for the actor?</summary>
The advantage is 1 + 12 − 10 = +3. Make that action more likely.
</details>

<details><summary>Every reward is raised by 100. What changes for the plain method, and for the one with a critic?</summary>
The plain one gets far noisier, since every action receives huge credit. With a critic, the usual level rises as well, and the difference stays the same.
</details>

## Key terms

* **Advantage:** how much better an action turned out than is usual in that situation.
* **Critic:** the part that estimates how good situations are.
* **Entropy bonus:** a small reward for keeping several actions possible.
