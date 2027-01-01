The plainest way to find out how good a situation is: be in it many times, see how each story ends, and take the average. This is called **Monte Carlo** learning, and it is the honest yardstick for everything cleverer.

**You need:** [[Value Functions]] and [[Law of Large Numbers]].

## A walk between two doors

Five squares in a row, with a door at each end. You start in the middle and step left or right at random. Leaving by the right door pays 1; by the left door, nothing.

```text
left door (0)   A   B   C   D   E   right door (1)
```

What is it worth to stand on D? By symmetry the true values are 1/6, 2/6, 3/6, 4/6 and 5/6. We know that; the learner does not. It only has walks.

After each walk, look at how it ended. Move the estimate of **every square visited** a little towards that outcome:

$$V(s) \leftarrow V(s) + \alpha\,\big[G - V(s)\big]$$

G is the **return**: everything earned from there until the end.

```python
import numpy as np
true = np.arange(1, 6) / 6

def walk(r):
    s, path = 2, []
    while 0 <= s < 5:
        path.append(s)
        s += r.choice([-1, 1])
    return path, float(s == 5)

r = np.random.default_rng(0)
V = np.full(5, 0.5)
for episode in range(1, 2001):
    path, outcome = walk(r)
    for s in path:
        V[s] += 0.01 * (outcome - V[s])
    if episode in (1, 100, 2000):
        print(f"after {episode:4} walks: {V.round(2)}")
print(f"true values:      {true.round(2)}")
```

```output
after    1 walks: [0.5 0.5 0.5 0.5 0.5]
after  100 walks: [0.37 0.43 0.54 0.68 0.75]
after 2000 walks: [0.14 0.35 0.55 0.72 0.86]
true values:      [0.17 0.33 0.5  0.67 0.83]
```

It works, with no map and no idea of the rules of the walk.

## What is good about it

* **No assumptions.** It uses only what really happened. If your description of the situation is poor, its averages are still honest averages.
* **It can look at one situation only.** To judge one position in a board game, play from there a thousand times. The rest can be ignored. We will use exactly this in [[Monte Carlo Tree Search]].

## What is bad about it

**You must wait for the end.** A walk ends soon. A conversation, a career or a power station may not. Until it is over, nothing is learned.

**The outcome is a noisy judge.** You were on E, one step from the prize, and by bad luck wandered all the way back and out of the left door. The return is 0, and E is marked down. Whatever happened *after* E was luck, and E gets the blame. The longer the story, the more luck is mixed into it.

Look at how much one outcome varies from square D:

```python
outcomes = []
for _ in range(5000):
    s = 3
    while 0 <= s < 5:
        s += r.choice([-1, 1])
    outcomes.append(float(s == 5))
print(f"from D: average {np.mean(outcomes):.2f}, but a single story is off by {np.mean(np.abs(np.array(outcomes) - 4 / 6)):.2f} on average")
```

```output
from D: average 0.66, but a single story is off by 0.45 on average
```

The average is right. Any single story is off by nearly half the whole scale. So it takes many.

The next lesson removes both problems with one idea: do not wait for the end. Ask the next square.

## Practise

<details><summary>Why does a small α suit this method?</summary>
Each outcome is noisy. A small step averages over many of them; a large one makes the estimate jump to whatever happened last.
</details>

<details><summary>Could you use this to learn while playing a game that never ends?</summary>
No. There is never a complete return to learn from. You would have to cut it into pieces, or use a method that learns at each step.
</details>

## Key terms

* **Episode:** one complete story, from a start to an end.
* **Return:** the total reward from a moment until the end, later rewards usually counting less.
* **Monte Carlo method:** estimating a quantity by averaging over random trials.
