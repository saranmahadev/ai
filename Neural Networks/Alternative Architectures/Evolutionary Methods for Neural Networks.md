Backpropagation needs a gradient. **Evolutionary methods** improve a network by **trying variations and keeping what works**, so they need only a score.

**You need:** [[Radial Basis Function Networks]].

## The loop

1. Start with a network, or a population of them.
2. Make copies with small random changes.
3. Score each one.
4. Keep or favour the better ones, and repeat.

## When a gradient gives nothing

A network with a **step** activation outputs only 0 or 1. Change a weight slightly and usually nothing changes, so the slope is zero almost everywhere. Evolution does not care.

```python
import numpy as np
rng = np.random.default_rng(0)
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float)
y = np.array([0, 1, 1, 0])                              # XOR

def predict(w, X):
    hidden = (X @ w[:4].reshape(2, 2) + w[4:6] > 0).astype(float)
    return (hidden @ w[6:8] + w[8] > 0).astype(int)

def score(w):
    return (predict(w, X) == y).sum()

best = rng.normal(size=9)
tried = 0
while score(best) < 4:
    children = best + rng.normal(0, 0.7, (20, 9))       # 20 mutated copies
    tried += 20
    top = max(children, key=score)
    if score(top) >= score(best):                       # ties allowed: drift across flat ground
        best = top
print("outputs:", predict(best, X), f"after {tried} networks tried")
```

```output
outputs: [0 1 1 0] after 620 networks tried
```

## Reading the search

It solves XOR, which a single layer cannot ([[The Perceptron]]), without computing any derivative. Accepting **ties** matters: on flat ground it lets the search wander until it finds a step up.

## The main families

| Method | What evolves |
| --- | --- |
| **Genetic algorithms** | a population, with crossover and mutation |
| **Evolution strategies** | one solution, updated using many noisy probes ([Salimans and others, 2017](https://arxiv.org/abs/1703.03864)) |
| **NEAT** | weights **and** the network's shape (Stanley and Miikkulainen, 2002) |

## The price

Each step spends many evaluations to learn a little, and the cost grows with the number of weights. For a large differentiable network, gradient descent ([[Gradient Descent]]) is far more efficient.

## Where it is still a good choice

* The score has no gradient: a simulator, a game, a physical test.
* Searching over **designs** or settings, such as [[Hyperparameter Tuning]].
* Many cheap computers and little communication: evaluations run in parallel.
* You want many different good solutions, not only one.

## Practise

<details><summary>Why can gradient descent not train this step network?</summary>
The output is flat almost everywhere, so the gradient is zero and gives no direction.
</details>

<details><summary>Your evaluation takes an hour. Is evolution a good idea?</summary>
Usually not without great parallelism, because it needs very many evaluations.
</details>

## Key terms

* **Mutation:** a small random change to a candidate solution.
