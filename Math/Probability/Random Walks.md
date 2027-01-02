Toss a coin: heads, one step to the right; tails, one to the left. After 100 tosses, where are you? On average, at the start. But you will hardly ever be there. How far off you are follows one simple law, and it turns up in stock prices, in drifting smoke and inside image generators.

**You need:** [[Variance and Standard Deviation]], [[Central Limit Theorem]] and [[Markov Chains]].

## Distance grows with the square root

Each step has mean 0 and variance 1. Variances of independent steps add up, so after n steps the variance is n, and the typical distance from the start is **√n**.

```python
import numpy as np
rng = np.random.default_rng(0)
steps = rng.choice([-1, 1], size=(20_000, 2500)).astype(np.int8)
place = np.cumsum(steps, axis=1, dtype=np.int32)
print("steps   average place   typical distance   √n")
for n in (25, 100, 400, 2500):
    p = place[:, n - 1]
    print(f"{n:5} {p.mean():12.1f} {np.sqrt((p.astype(float) ** 2).mean()):16.1f} {n ** 0.5:10.1f}")
```

```output
steps   average place   typical distance   √n
   25          0.0              5.0        5.0
  100         -0.0             10.0       10.0
  400         -0.1             20.1       20.0
 2500         -0.1             49.9       50.0
```

To get twice as far you must wait **four** times as long. Someone walking straight ahead gets 2,500 steps away in 2,500 steps. The random walker gets 50.

## The steps are forgotten

By the [[Central Limit Theorem]], the sum of many steps is nearly normal, whatever one step looks like. Coin tosses or steps of random length: after a while nobody can tell. Only the variance per step survives.

So you can make the steps smaller and more frequent, and keep the variance per second the same. In the limit you get a path that wiggles at every scale and never has a slope. It is called **Brownian motion**, after the botanist who watched grains of pollen jitter in water. In [1905](https://doi.org/10.1002/andp.19053220806) Einstein explained the jitter by the knocks of molecules, and so gave strong evidence that molecules exist.

## Patterns that aren't there

Look at four walks of pure chance:

```python
for i in range(4):
    path = place[i, ::50]
    low, high = path.min(), path.max()
    print("".join("▁▂▃▄▅▆▇█"[int(7 * (v - low) / (high - low))] for v in path), f"  ends at {path[-1]}")
```

```output
▁▁▁▁▂▂▂▂▃▄▄▄▄▄▄▄▄▅▅▅▆▅▅▅▅▅▅▄▄▅▅▅▅▄▄▄▅▅▆▇▆▆▆▆▅▅▆▇▇█   ends at 103
▆▆▇▆▆▆▆▇▇▇██▇▇▇▇▆▆▆▇▇█▇▆▆▅▄▄▄▄▃▃▃▂▂▁▂▂▁▁▁▁▁▁▁▁▁▁▁▁   ends at -81
▇█▇▇▆▇▆▆▆▆▆▆▅▄▅▅▅▆▆▆▆▆▅▅▄▄▄▄▄▄▃▃▃▃▂▃▃▂▁▂▂▂▁▁▃▂▂▁▁▁   ends at -63
▁▁▁▁▁▁▁▁▂▂▃▃▃▃▃▃▃▃▃▃▃▃▄▃▃▄▃▃▄▄▃▄▄▄▅▅▅▅▅▅▆▆▆▆▇▇▇█▇▇   ends at 99
```

You see trends, turning points and long climbs. There are none. People reliably find a story in such a curve, which is why charts of prices are so seductive.

Two walks that have nothing to do with each other also look related:

```python
def correlation(a, b):
    return np.corrcoef(a, b)[0, 1]
walks = [correlation(place[2 * i], place[2 * i + 1]) for i in range(2000)]
jumps = [correlation(steps[2 * i], steps[2 * i + 1]) for i in range(2000)]
print(f"correlation above 0.5 in size:  walks {np.mean(np.abs(walks) > 0.5):.0%}   their steps {np.mean(np.abs(jumps) > 0.5):.0%}")
```

```output
correlation above 0.5 in size:  walks 39%   their steps 0%
```

If you compare two quantities that wander, compare their **changes**, and not their levels.

## Will it come back?

On a line, the walker comes back to the start with certainty, though you may wait very long. In a plane too. In three-dimensional space, it gets lost: the chance of ever returning is only about a third. "A drunk man finds his way home, but a drunk bird may be lost for ever", as the mathematician Kakutani put it.

It has a practical side. If you gamble in a fair game with limited money against a bank with unlimited money, the walk touches zero sooner or later. You are ruined, in a fair game.

## Noise as a tool

Add a little random noise to a picture, again and again, and each pixel makes a random walk. After enough steps nothing is left of the picture, and you know exactly what the result looks like: a normal distribution, with a variance that has been adding up.

**Image generators** learn to run this walk backwards. The step-by-step version and the smooth one, with equations for random motion, turned out to be the same thing ([Song and others, 2020](https://arxiv.org/abs/2011.13456)). You'll find it in the [[Deep Learning]] course.

## Where the √n law fails

* **Steps that depend on each other.** If a step to the right makes the next one likelier to be to the right too, the walker gets further.
* **Rare giant steps.** If the variance of a step is infinite, single jumps decide everything. The floods and crashes of the real world are often nearer to this.
* **A drift.** With even a small lean to one side, the distance grows with n, and overtakes the √n sooner or later.

## Practise

<details><summary>A price moves randomly by about 1% a day. By how much in a year of 250 trading days?</summary>
About √250 ≈ 16%, if the days are independent and there is no drift.
</details>

<details><summary>Steps lean slightly to the right: on average 0.1 each, with a typical size of 1. After how many steps is the drift as large as the wandering?</summary>
0.1n = √n gives n = 100.
</details>

## Key terms

* **Random walk:** the running sum of random steps.
* **Brownian motion:** the limit of ever smaller and faster random steps.
* **Drift:** the average step, if it isn't zero.
