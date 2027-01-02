Every method so far assumed a world that stays the same while you learn. Put a second learner into it, and that stops being true. Its policy changes, so the rewards for your actions change, and what you learned yesterday may be wrong today.

**You need:** [[Actor-Critic Methods]] and [[Game Theory]].

## A moving target

For a single agent, the world is a fixed thing to be worked out. With two, each is part of the other's world. Both are shooting at a target that moves because they shoot at it.

Here is the smallest example. Two players each choose heads or tails. The first wins if they match, the second if they differ. There is no pair of fixed choices that both are happy with ([[Game Theory]]).

```python
import numpy as np
rng = np.random.default_rng(0)

def play(both_learn, steps=200_000, rate=0.02):
    z = np.zeros(2)                                              # each player's leaning towards heads
    track, total = [], np.zeros(2)
    for t in range(steps):
        p = 1 / (1 + np.exp(-z))                                 # chance of heads for each
        if not both_learn:
            p[1] = 0.7                                           # a fixed opponent
        a = rng.random(2) < p
        reward = np.array([1.0, -1.0]) if a[0] == a[1] else np.array([-1.0, 1.0])
        for i in (0, 1):
            if both_learn or i == 0:
                z[i] += rate * reward[i] * ((1 if a[i] else 0) - p[i])    # push towards what paid
        total += p
        if t % (steps // 4) == 0:
            track.append((t, round(float(p[0]), 2)))
    return track, (total / steps).round(2)

for name, both in (("against a fixed opponent", False), ("when both learn", True)):
    track, average = play(both)
    print(f"{name:24} chance of heads over time: {[p for _, p in track]}   average {average[0]}")
```

```output
against a fixed opponent chance of heads over time: [0.5, 1.0, 1.0, 1.0]   average 1.0
when both learn          chance of heads over time: [0.5, 0.11, 0.03, 0.98]   average 0.5
```

Against a fixed opponent the learner settles: it plays heads nearly always, and wins. When both learn, neither settles. The readings jump from 0.11 to 0.98 and back: they are chasing each other round a circle, and the readings catch it at different points.

That is not a fault in the method. The circle **is** the right behaviour, in the sense that any fixed habit would be punished by the other. What counts here is the **average** over time, and that comes out near half and half, which is the unexploitable way to play.

## What breaks

* **Old experience is wrong.** A store of past steps ([[Learning from Imagined Experience]]) holds rewards earned against an opponent who no longer plays that way.
* **Blame is hard to place.** The team lost. Whose move was the bad one? With one shared reward, every agent sees noise made by the others.
* **Two who learn together can agree on something poor,** and neither can leave it alone.

## What helps

**Train together, act apart.** During training, let each agent's critic see **everything**: all the observations and all the actions. Then its judgement of a move doesn't wobble when the others change. The policy itself sees only what that agent can really see, so it still works alone afterwards ([Lowe and others, 2017](https://arxiv.org/abs/1706.02275)).

**Play against yourself, and against your past.** Keep old versions of the policy and mix them into the opponents. That stops the circling above: you can't specialise against one opponent, because the next one is different. Programs that reached top human level at Go and StarCraft were trained this way ([Vinyals and others, 2019](https://doi.org/10.1038/s41586-019-1724-z)).

**Give each agent its own share of the reward** where you can. "The team scored" teaches less than "your pass made the goal possible".

## How do you know it's improving?

This is the part people get wrong. With one agent, the reward curve tells you. With several, a rising curve may only mean that the **opponents got worse**.

So keep a fixed set of opponents that never learn, and measure against those. Or ask the harder question: if somebody now trained a fresh policy **against** yours, how well would they do? The less they could gain, the better yours really is.

## Where it turns up

Trading, traffic, auctions, warehouse robots, and any product where many copies of your own system meet each other. Also every setting where one model answers and another judges, which the [[Agents]] course takes up.

## Practise

<details><summary>Your agent's score rises for a week, and then falls without any change to it. What happened?</summary>
The others learned. Your measure of success was relative to them, so it said more about them than about you.
</details>

<details><summary>Why can a critic that sees everything be used in training, but not afterwards?</summary>
In use, each agent sees only its own observations. The critic is thrown away after training; only the policy is kept.
</details>

## Key terms

* **Non-stationarity:** the world changing because the other learners change.
* **Centralised training, decentralised execution:** a critic that sees everything, and policies that see only their own part.
* **Self-play:** training against copies and older versions of yourself.
