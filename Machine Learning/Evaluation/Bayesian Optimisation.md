One training run takes a night. You can afford twenty. A grid would waste half of them on settings that were hopeless from the start. Instead, after each run ask: given everything I have seen, **which one is most worth trying next?**

**You need:** [[Hyperparameter Tuning]] and [[Gaussian Processes]].

## Guess the landscape

After five runs, you know the score at five settings. Draw a smooth curve through them. Between the points you are unsure, and far from them very unsure.

That is just what a [[Gaussian Processes|Gaussian process]] gives: at every setting a guess, and how sure it is. It costs a moment, where a real run costs a night. So search the **guess** as thoroughly as you like, and spend the night only on the winner.

## Hope against knowledge

Which one is the winner? Not simply the best guess. Then you would only ever try the neighbourhood of what you know. And not simply the least known, or you would wander about in the desert.

A good rule is the **expected improvement**: on average, by how much would this setting beat the best so far? A setting scores if its guess is good, **or** if it is so uncertain that it could well be great.

```python
import numpy as np
from math import erf
Phi = np.vectorize(lambda z: 0.5 * (1 + erf(z / 2 ** 0.5)))
phi = lambda z: np.exp(-z ** 2 / 2) / np.sqrt(2 * np.pi)

def score(x):                                                 # the expensive experiment: two hills, one higher
    return 0.70 * np.exp(-(x - 1.5) ** 2 / 0.8) + 0.95 * np.exp(-(x - 7.2) ** 2 / 0.25)

grid = np.linspace(0, 10, 501)
K = lambda a, b: 0.15 * np.exp(-(a[:, None] - b[None]) ** 2 / (2 * 0.6 ** 2))

def guess(X, Y):
    inv = np.linalg.inv(K(X, X) + 1e-6 * np.eye(len(X)))
    k = K(grid, X)
    mean = Y.mean() + k @ inv @ (Y - Y.mean())
    sd = np.sqrt(np.clip(0.15 - np.einsum("ij,jk,ik->i", k, inv, k), 1e-12, None))
    return mean, sd

X = np.array([1.0, 5.0, 9.0]); Y = score(X)
for run in range(4, 16):
    mean, sd = guess(X, Y)
    z = (mean - Y.max() - 0.01) / sd
    gain = (mean - Y.max() - 0.01) * Phi(z) + sd * phi(z)      # expected improvement
    x = grid[gain.argmax()]
    X, Y = np.append(X, x), np.append(Y, score(x))
    print(f"run {run:2}: try {x:5.2f} → {score(x):.3f}   best so far {Y.max():.3f}")
```

```output
run  4: try  0.42 → 0.163   best so far 0.512
run  5: try  1.52 → 0.700   best so far 0.700
run  6: try  2.22 → 0.366   best so far 0.700
run  7: try  7.00 → 0.810   best so far 0.810
run  8: try  6.54 → 0.166   best so far 0.810
run  9: try  7.36 → 0.858   best so far 0.858
run 10: try  7.20 → 0.950   best so far 0.950
run 11: try  3.56 → 0.003   best so far 0.950
run 12: try 10.00 → 0.000   best so far 0.950
run 13: try  5.68 → 0.000   best so far 0.950
run 14: try  4.26 → 0.000   best so far 0.950
run 15: try  2.86 → 0.069   best so far 0.950
```

You can watch it change its mind. It looks around the first hill, then goes to where it knows nothing, comes upon the second hill, and climbs it.

## Against luck

```python
rng = np.random.default_rng(0)
random_best = np.array([score(rng.uniform(0, 10, 15)).max() for _ in range(2000)])
print(f"15 random tries: on average {random_best.mean():.3f}, above 0.94 in {np.mean(random_best > 0.94):.0%} of cases")
```

```output
15 random tries: on average 0.769, above 0.94 in 14% of cases
```

Random search is still a good opponent. It is simple, runs in parallel, and with enough runs it gets there as well. The clever way pays off when runs are **dear**.

## In practice

* **Start with some random runs.** With two or three points, the guess is worthless.
* **Search rates and sizes on a log scale** ([[Hyperparameter Tuning]]). The steps from 0.001 to 0.01 and from 0.01 to 0.1 should be equally long.
* **Noise.** The same setting gives a slightly different score each time. Tell the process, or it will chase lucky runs.
* **Several at once.** With four machines, it must choose four settings together that aren't all alike.
* Libraries such as Optuna do all this. Many use tree-shaped guesses in place of Gaussian processes, and these cope better with settings like "which optimiser".

The method became popular for tuning models with [Snoek and others (2012)](https://arxiv.org/abs/1206.2944). It is used just as much for real experiments: mixing alloys, growing crystals, adjusting machines.

## Where it stops working

With more than about twenty settings, there is too much empty space, and it is hardly better than chance. Then first find out which few settings matter. And when you can watch a run fail early, stopping bad runs quickly saves more than choosing them cleverly.

## Practise

<details><summary>What would happen if it always tried the setting with the best guess?</summary>
It would circle around the first hill and never discover the second.
</details>

<details><summary>One run takes two seconds. Should you use this?</summary>
No. Try thousands at random. Choosing would take longer than trying.
</details>

## Key terms

* **Surrogate:** a cheap model of the expensive experiment.
* **Expected improvement:** how much a setting is likely to beat the best so far, on average.
* **Exploration and exploitation:** trying the unknown against improving the known.
