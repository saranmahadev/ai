**Mechanistic interpretability** tries to reverse-engineer the computation inside a network: which parts do what, tested by **changing them**.

**You need:** [[Interpretability and Attribution]] and [[Probing Representations]].

## Why intervene

A weight or a correlation suggests what a part does. Only changing the part and seeing what happens shows that the network relies on it.

## A network with a known task

Six input bits; the answer is bit 0 XOR bit 1. Bits 2–5 are distractions. Train 24 hidden units, then look.

```python
import numpy as np
rng = np.random.default_rng(0)
X = np.array([[(n >> i) & 1 for i in range(6)] for n in range(64)], float)
y = (X[:, 0] != X[:, 1]).astype(float)

W1, b1, W2, b2 = rng.normal(0, 0.5, (6, 24)), np.zeros(24), rng.normal(0, 0.5, 24), 0.0
for step in range(5000):
    h = np.maximum(X @ W1 + b1, 0)
    p = 1 / (1 + np.exp(-(h @ W2 + b2)))
    d = (p - y) / 64
    dh = np.outer(d, W2) * (h > 0)
    W1 -= 0.5 * (X.T @ dh + 0.003 * W1)                 # a little weight decay keeps it tidy
    b1 -= 0.5 * dh.sum(0)
    W2 -= 0.5 * (h.T @ d + 0.003 * W2)
    b2 -= 0.5 * d.sum()

def hidden(x):
    return np.maximum(x @ W1 + b1, 0)

def answer(h):
    return (h @ W2 + b2 > 0).astype(float)

print(f"accuracy on all 64 inputs: {np.mean(answer(hidden(X)) == y):.2f}")
used = np.abs(W1).max(0) * np.abs(W2)
important = [i for i in np.argsort(-used) if used[i] > 0.1 * used.max()]
print(f"units with real influence: {len(important)} of 24")
print("largest input weight per bit:", np.round(np.abs(W1[:, important]).max(1), 1))
```

```output
accuracy on all 64 inputs: 1.00
units with real influence: 12 of 24
largest input weight per bit: [1.4 1.4 0.  0.  0.  0. ]
```

The weights say the network learned to ignore bits 2–5. That is a **hypothesis**.

## Test it by intervening

Remove everything but the influential units, then scramble the irrelevant inputs:

```python
keep = np.zeros(24)
keep[important] = 1
print(f"only the {len(important)} units:  accuracy {np.mean(answer(hidden(X) * keep) == y):.2f}")
print(f"without them:    accuracy {np.mean(answer(hidden(X) * (1 - keep)) == y):.2f}")

noisy = X.copy()
noisy[:, 2:] = rng.integers(0, 2, (64, 4))
print(f"bits 2–5 scrambled: accuracy {np.mean(answer(hidden(noisy)) == y):.2f}")
```

```output
only the 12 units:  accuracy 1.00
without them:    accuracy 0.50
bits 2–5 scrambled: accuracy 1.00
```

Now the claim is supported: these units are **enough**, and they are **needed**.

## Reading the interventions

Keeping only 12 of 24 units loses nothing, and removing them drops accuracy to 0.50, which is chance. Scrambling bits 2 to 5 changes nothing. Three different experiments agree with the story the weights suggested.

## The same idea at scale

* **Ablation:** remove a part and measure the damage.
* **Activation patching:** run on two inputs, copy an internal value from one into the other, and see whether the answer follows.
* **Circuits:** connected parts that carry out one step, such as the [induction heads](https://arxiv.org/abs/2209.11895) that copy repeated patterns in Transformers.
* **Superposition:** more features than neurons, overlapping ([Elhage and others, 2022](https://arxiv.org/abs/2209.10652)). **Sparse autoencoders** are used to pull them apart ([Bricken and others, 2023](https://transformer-circuits.pub/2023/monosemantic-features)).

Full explanations exist only for small pieces of large models.

## Practise

<details><summary>Why is looking at weights not enough?</summary>
A story read from weights must be checked by changing the part and seeing the behaviour change as predicted.
</details>

## Key terms

* **Ablation:** removing a component to measure its role.
