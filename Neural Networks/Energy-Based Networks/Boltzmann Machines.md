Make a Hopfield network's units **random**, and add **hidden** units. It stops being a memory of exact patterns and becomes a model of how likely each pattern is.

**You need:** [[Energy Functions and Attractor Dynamics]] and [[Content-Addressable Memory and Capacity]].

## Why add randomness

A Hopfield network can only go downhill, so it stops in the first valley it meets. Allowing occasional uphill steps lets the state leave a shallow valley, and the long-run share of time in each state becomes a probability.

## Random updates

A unit turns on with probability

$$P(s_i = 1) = \frac{1}{1 + e^{-h_i / T}}$$

Run long enough, the network visits states with probability proportional to e^(−E/T), the **Boltzmann distribution**.

```python
import numpy as np
from itertools import product
rng = np.random.default_rng(0)
W = np.array([[0, 2.0, -1], [2.0, 0, 0.5], [-1, 0.5, 0]])
b = np.array([-0.5, -0.5, 0.0])
states = np.array(list(product([0, 1], repeat=3)))
p = np.exp([0.5 * s @ W @ s + b @ s for s in states])
p /= p.sum()

s, counts = np.zeros(3), np.zeros(8)
for _ in range(100000):
    i = rng.integers(3)
    s[i] = rng.random() < 1 / (1 + np.exp(-(W[i] @ s + b[i])))
    counts[int(s @ [4, 2, 1])] += 1
print("state    ", " ".join("".join(map(str, x)) for x in states))
print("exact    ", " ".join(f"{v:.2f}" for v in p))
print("sampled  ", " ".join(f"{v:.2f}" for v in counts / counts.sum()))
```

```output
state     000 001 010 011 100 101 110 111
exact     0.11 0.11 0.07 0.11 0.07 0.03 0.31 0.19
sampled   0.11 0.11 0.07 0.11 0.07 0.02 0.32 0.19
```

## Reading the two rows

The sampled frequencies match the exact probabilities to within 0.01. That agreement is the point: running the simple local rule **is** sampling from the distribution. The catch is how long it takes on large networks.

## Temperature and annealing

At high T the network wanders freely; at low T it mostly goes downhill. Lowering T gradually (**simulated annealing**) helps escape shallow valleys.

```bench
id: boltzmann-anneal
title: Cool it down
fallback: Change the temperature and watch how often the state escapes a shallow valley.
```

## Learning

To make the data probable, adjust each weight by the difference between two correlations:

$$\Delta w_{ij} \propto \langle s_i s_j\rangle_{\text{data}} - \langle s_i s_j\rangle_{\text{model}}$$

The first is measured with the visible units clamped to data, the second with the network running freely. It is a local rule, but estimating both by sampling is very **slow**, which motivates [[Restricted Boltzmann Machines]].

Source: Ackley, Hinton and Sejnowski, [A learning algorithm for Boltzmann machines](https://doi.org/10.1207/s15516709cog0901_7) (1985).

## Practise

<details><summary>What happens as T approaches zero?</summary>
Updates become the deterministic rule of a Hopfield network.
</details>

## Key terms

* **Hidden unit:** a unit that no data is assigned to; it captures structure.
