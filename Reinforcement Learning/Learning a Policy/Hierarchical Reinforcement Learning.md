"Go to the kitchen" is one decision. For an agent that moves a centimetre at a time, it is four hundred. Every one of them must be credited with the eventual success, and the reward is far away. Give it some **larger moves**, and the problem shrinks.

**You need:** [[Value Functions]] and [[Looking Several Steps Ahead]].

## How far must the news travel?

A reward at the end has to be carried back, step by step, to the first move. The longer the chain, the longer it takes ([[Q-Learning]]).

Here an agent must cross 40 squares to reach a reward. Once it has only single steps, and once it also has a move of ten squares at a time.

```python
import numpy as np
rng = np.random.default_rng(0)
N, goal = 40, 39

def learn(big_move, episodes=300, rate=0.5, gamma=0.97, eps=0.2):
    moves = [1, -1] + ([10] if big_move else [])
    Q = rng.normal(0, 0.01, (N, len(moves)))                     # no two actions look identical at the start
    lengths = []
    for _ in range(episodes):
        s, steps = 0, 0
        while s != goal and steps < 2000:
            a = rng.integers(len(moves)) if rng.random() < eps else int(Q[s].argmax())
            jump = moves[a]
            s2 = min(max(s + jump, 0), goal)
            steps += abs(jump)                                   # a big move costs as many steps as it covers
            r = 1.0 if s2 == goal else 0.0
            Q[s, a] += rate * (r + (gamma ** abs(jump)) * Q[s2].max() * (s2 != goal) - Q[s, a])
            s = s2
        lengths.append(steps)
    return lengths

for name, big in (("single steps only", False), ("with a move of ten", True)):
    L = np.mean([learn(big) for _ in range(5)], axis=0)
    print(f"{name:20} steps in episode 1: {L[0]:6.0f}   episodes 140-150: {L[140:150].mean():6.1f}   last 50: {L[-50:].mean():5.1f}")
```

```output
single steps only    steps in episode 1:   2000   episodes 140-150:   47.5   last 50:  48.6
with a move of ten   steps in episode 1:     71   episodes 140-150:   42.6   last 50:  42.1
```

On its first episode, the agent with only single steps wanders until the cap of 2,000 and never arrives. The other is there in 71. By episode 150 one is at 42.6 squares, close to the 39 that are unavoidable, and the other is still at 47.5, and stays there.

Both cross the same number of squares. The difference is the number of **decisions** the journey takes. Four decisions instead of forty means the reward at the end has a much shorter chain to travel back along, and one wrong turn costs less.

## Options: a move with a beginning and an end

The usual way of writing this down is an **option** ([Sutton, Precup and Singh, 1999](https://doi.org/10.1016/S0004-3702%2899%2900052-1)). An option has three parts:

* where it may be started,
* a policy it follows while it runs,
* a rule for when it stops.

"Go to the door" is an option. Once you have a few, the top level chooses among options instead of among muscle movements, and every method you know works unchanged at that level.

## Where do the options come from?

| Way | How | Trouble |
| --- | --- | --- |
| **By hand** | a person names the useful moves | needs someone who knows the task |
| **Sub-goals** | learn to reach places that many routes pass through, such as doors | finding them is its own problem |
| **Two levels, learned together** | a manager sets a direction, a worker follows it | the worker changes while the manager learns from it |
| **From demonstrations** | cut recorded behaviour into repeated pieces | only as good as the records |

The third is how most deep versions work: a manager picks a goal every ten steps, and a worker is rewarded for getting there ([Vezhnevets and others, 2017](https://arxiv.org/abs/1703.01161)).

## What you pay for it

* **The wrong moves limit you.** If no option leads where the best route goes, the agent cannot take it. It will learn the best route **among the ones it can describe**.
* **Coarse decisions lose detail.** Committing for ten steps means not reacting for ten steps.
* **Two learners again.** While the manager learns which option to call, the options themselves are changing underneath it.

## Is it worth it?

Where rewards come late and the same small routines keep recurring, it helps a great deal. Where every step matters and the task is short, it adds machinery and buys nothing.

You have met the same idea elsewhere. An agent that calls a tool is choosing an option: one decision that stands for many small actions, which is where the [[Agents]] course begins.

## Practise

<details><summary>Why does a larger move make the reward easier to learn from, when the distance is the same?</summary>
Value is passed back one decision at a time. Ten squares in one decision carries the news ten times as far.
</details>

<details><summary>An option never stops. What have you built?</summary>
A whole policy. Options are useful because they hand control back.
</details>

## Key terms

* **Option:** a policy with a condition for starting and a condition for stopping.
* **Temporal abstraction:** deciding at the level of moves rather than single steps.
* **Sub-goal:** a place worth reaching on the way to the real goal.
