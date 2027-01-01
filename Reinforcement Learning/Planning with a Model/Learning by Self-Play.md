How can a program become better than every teacher? By playing against **itself**. It always has an opponent of exactly its own strength. AlphaZero did this from nothing but the rules, and within a day was beyond any human at chess, shogi and Go.

**You need:** [[Monte Carlo Tree Search]] and [[Policy Gradients]].

## Two that help each other

Thinking ahead is slow and good. Intuition is fast and rough. People have both, and so does AlphaZero ([Silver and others, 2017](https://arxiv.org/abs/1712.01815)):

* A **network** looks at a position and says at once which moves look natural, and who is ahead.
* A **tree search** uses these opinions to think ahead, and comes up with something better.

Then comes the trick. Train the network to **predict what the search found**. Now its first impression is as good as the earlier long thought. Use the improved network in a new search, and that search is better still.

![The network guides the search; the search plays games against itself; the results train the network.](_figures/selfplay.svg)

The search improves the network, and the network improves the search.

## How intuition guides the search

Plain tree search has to try each move at least once. With 250 moves in a Go position, that wastes almost everything. The network's opinion P(move) is put into the bonus:

$$\text{choose the largest}\quad \frac{W}{N} + c\,P\,\frac{\sqrt{\text{all visits}}}{1 + N}$$

W/N is the average result so far. The second part is large for moves the network likes and that have been visited little.

Here is a position with 50 moves. Only one is good, and the results are noisy. We count how much of 100 rounds of thought goes to the good one.

```python
import numpy as np

def share_on_good_move(prior_on_good, rounds=100, seed=0, moves=50):
    r = np.random.default_rng(seed)
    truth = np.full(moves, -0.2); truth[17] = 0.4                        # move 17 is the good one
    prior = np.full(moves, (1 - prior_on_good) / (moves - 1)); prior[17] = prior_on_good
    N, W = np.zeros(moves), np.zeros(moves)
    for _ in range(rounds):
        average = np.where(N > 0, W / np.maximum(N, 1), 0)
        m = np.argmax(average + 1.5 * prior * np.sqrt(N.sum() + 1) / (1 + N))
        N[m] += 1
        W[m] += r.normal(truth[m], 0.5)
    return N[17] / rounds

for name, p in (("knows nothing (every move 2%)", 0.02), ("has a hunch (10%)", 0.10), ("is misled (0.1%)", 0.001)):
    print(f"network {name:30} good move gets {np.mean([share_on_good_move(p, seed=s) for s in range(200)]):.0%} of the thought")
```

```output
network knows nothing (every move 2%)  good move gets 45% of the thought
network has a hunch (10%)              good move gets 86% of the thought
network is misled (0.1%)               good move gets 0% of the thought
```

A mere hunch, 10% where chance would be 2%, makes a large difference: the search finds out the rest. And a network that is **wrong** can hide a good move from the search. This is why AlphaZero adds some randomness to the opinions at the start of each search while it trains. Without it, a blind spot would teach itself for ever.

## Why self-play works so well

* **The opponent is always right for you.** Against a master a beginner learns nothing, as every game is lost. Against itself, half are won.
* **Endless data,** at the price of computing.
* **No human habits to copy.** AlphaGo, the earlier version, began with human games. AlphaGo Zero did without, became stronger, and played moves that masters first took for mistakes.

## Where it can go round in circles

In rock–paper–scissors, learning to beat your last self leads from rock to paper to scissors and back to rock. You always improve against the last version and never get anywhere. Games in which strategies beat each other in a ring have this problem.

The remedy is to play against a **collection** of earlier selves, and against opponents trained to find your weaknesses. The [StarCraft program AlphaStar](https://doi.org/10.1038/s41586-019-1724-z) (2019) kept a whole league of them.

## What it needs

It needs a world you can **simulate perfectly**, with a clear **winner**. Board games have both. Most of life has neither.

[MuZero](https://arxiv.org/abs/1911.08265) (2019) removed one of the conditions: it learns its own model of what matters for planning, and was not even told the rules. And the pattern "think long, then learn to do it quickly" has travelled far beyond games. It can be recognised in language models that are trained on their own best reasoning ([[Reinforcement Learning and Language Models]]).

## Practise

<details><summary>What does the network learn to predict, if nobody labels the positions?</summary>
Two things produced by the play itself: the moves the search settled on, and who finally won.
</details>

<details><summary>Why keep some randomness in the opinions while training?</summary>
Otherwise a good move the network wrongly dismisses is never searched, never found to be good, and the network never learns better.
</details>

## Key terms

* **Self-play:** learning from games against copies of oneself.
* **Policy network and value network:** quick opinions on which move to try, and on who is ahead.
