A **Markov chain** moves between states at random, with the next state depending only on the present one. A matrix describes it, and its long-run behaviour follows from that matrix.

**You need:** [[Conditional Probability]], [[Matrix Multiplication]] and [[Sequences and Series]].

## The property and the matrix

P(next | present, past) = P(next | present). Entry (i, j) of the **transition matrix** is the chance of going from i to j, so each row adds to 1.

![Two states, sunny and rainy, with arrows for staying and switching labelled with probabilities.](_figures/chain.svg)

If p is a row of state probabilities now, pP is the row one step later, and pPⁿ after n steps.

```python
import numpy as np
P = np.array([[0.8, 0.2], [0.4, 0.6]])          # sunny, rainy
p = np.array([1.0, 0.0])
for day in range(1, 11):
    p = p @ P
    if day in (1, 2, 3, 10):
        print(day, np.round(p, 5))
```

```output
1 [0.8 0.2]
2 [0.72 0.28]
3 [0.688 0.312]
10 [0.6667 0.3333]
```

## Forgetting where you started

Start sunny or rainy: after ten steps the probabilities are the same, about two thirds sunny. Each step mixes the information about the start with chance until nothing of it remains.

## The stationary distribution

π = πP is unchanged by a step. Here 0.2 π(sunny) = 0.4 π(rainy), so π = (2/3, 1/3). It is an eigenvector of Pᵀ with eigenvalue 1.

```python
values, vectors = np.linalg.eig(P.T)
pi = np.real(vectors[:, np.argmax(np.real(values))])
print(np.round(pi / pi.sum(), 5), np.round(np.sort(np.real(values)), 3))
```

```output
[0.66667 0.33333] [0.4 1. ]
```

The distance from π shrinks each step by the second eigenvalue, 0.4.

## When does it settle?

A finite chain has one stationary distribution and approaches it from any start if it is **irreducible** (every state can reach every other) and **aperiodic** (returns are not locked to a fixed cycle). A chain that swaps two states every step has π = (1/2, 1/2) and never converges to it.

## PageRank

A web surfer follows a random link, and sometimes jumps anywhere. The share of time spent on each page ranks it.

```python
links = {0: [1, 2], 1: [2], 2: [0], 3: [2]}
n, d = 4, 0.85
M = np.full((n, n), (1 - d) / n)
for i, out in links.items():
    for j in out:
        M[i, j] += d / len(out)
rank = np.full(n, 1 / n)
for _ in range(100):
    rank = rank @ M
print(np.round(rank, 3))
```

```output
[0.373 0.196 0.394 0.038]
```

## Beyond

Adding actions and rewards gives a **Markov decision process**, the frame of reinforcement learning, later in [[Machine Learning]]. **Hidden** Markov models observe only noisy signs of the state. A model that predicts the next word from the last few is a Markov chain over short contexts.

## Practise

<details><summary>Is text a Markov chain over single words?</summary>
Only roughly: the next word depends on much more than the last one.
</details>

## Key terms

* **Transition matrix:** probabilities of moving between states.
* **Stationary distribution:** unchanged by a step.
