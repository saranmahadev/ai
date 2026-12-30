A Hopfield network can hold only so many patterns. Past a limit, their traces interfere and recall collapses.

**You need:** [[Hopfield Networks]] and [[Energy Functions and Attractor Dynamics]].

## Sharing the same wires

All memories are written into the same weights. Each one adds a little disturbance to every other, much as many voices in one room do, and past a point none can be picked out.

## Where the noise comes from

The input to a unit of a stored pattern is a **signal** (the pattern itself) plus **crosstalk** from the other patterns. Crosstalk grows like √(P/N) for P random patterns in N units; when it beats the signal, a unit flips.

## Measure it

```python
import numpy as np
rng = np.random.default_rng(0)
N = 200

def overlap_after_recall(P):
    patterns = rng.choice([-1, 1], (P, N))
    W = patterns.T @ patterns / N
    np.fill_diagonal(W, 0)
    total = 0
    for p in patterns[:10]:
        s = p.copy()                                    # start exactly on the memory
        for sweep in range(20):
            for i in rng.permutation(N):
                s[i] = 1 if W[i] @ s >= 0 else -1
        total += np.mean(s == p)
    return total / len(patterns[:10])

for P in (10, 20, 28, 34, 50):
    print(f"{P:2} patterns ({P / N:.2f} per unit): {overlap_after_recall(P):.0%} of cells still right")
```

```output
10 patterns (0.05 per unit): 100% of cells still right
20 patterns (0.10 per unit): 100% of cells still right
28 patterns (0.14 per unit): 100% of cells still right
34 patterns (0.17 per unit): 93% of cells still right
50 patterns (0.25 per unit): 78% of cells still right
```

```bench
id: hopfield-capacity
title: Fill the memory
fallback: Store more patterns and watch recall become unreliable.
```

Analysis puts the limit near **0.138 N** random patterns for large networks ([Amit, Gutfreund and Sompolinsky, 1985](https://doi.org/10.1103/PhysRevLett.55.1530)).

## Reading the collapse

Up to 28 patterns in 200 units every cell is right. At 34 it is 93% and at 50 only 78%. The decline sets in near the theoretical 0.138 N, about 28 here, and each further pattern damages all the old ones as well as itself.

## Getting more

* **Correlated** patterns (like letters) do worse than random ones.
* The pseudo-inverse learning rule stores more.
* **Higher-order** energy functions raise capacity dramatically ([Krotov and Hopfield, 2016](https://arxiv.org/abs/1606.01164); [Demircigil and others, 2017](https://arxiv.org/abs/1702.01929)).

## Practise

<details><summary>Roughly how many random patterns fit in 1,000 units?</summary>
About 138.
</details>

## Key terms

* **Capacity:** how many patterns can be stored and reliably recalled.
