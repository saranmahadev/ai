A **Hopfield network** stores patterns in its connections. Start it from a damaged pattern and it settles into the stored one: memory **by content**, not by address.

**You need:** [[The McCulloch-Pitts Neuron]] and [[Matrix Multiplication]].

![Every unit connects to every other; the state moves until no unit wants to change.](_figures/hopfield.svg)

## Memory by content

A computer finds a file by its address. You can recall a song from three notes. A Hopfield network works the second way: the partial pattern itself is the query.

## The network

N units, each +1 or −1, all connected symmetrically with no self-connections.

* **Store** with a Hebbian rule: wᵢⱼ = (1/N) Σ over patterns of pᵢ pⱼ.
* **Recall** by updating one unit at a time to the sign of its input, sᵢ ← sign(Σⱼ wᵢⱼ sⱼ), until nothing changes.

## Store three letters

```python
import numpy as np
rng = np.random.default_rng(0)

SHAPES = {"T": ["#####", "..#..", "..#..", "..#..", "..#.."],
          "L": ["#....", "#....", "#....", "#....", "#####"],
          "X": ["#...#", ".#.#.", "..#..", ".#.#.", "#...#"]}
patterns = np.array([[1 if c == "#" else -1 for row in art for c in row] for art in SHAPES.values()])

def train(patterns):
    W = patterns.T @ patterns / patterns.shape[1]        # Hebbian: strengthen units that agree
    np.fill_diagonal(W, 0)
    return W

def energy(W, s):
    return -0.5 * s @ W @ s

def recall(W, s, trace=None):
    s = s.copy()
    while True:
        changed = False
        for i in rng.permutation(len(s)):                # one unit at a time
            new = 1 if W[i] @ s >= 0 else -1
            if new != s[i]:
                s[i], changed = new, True
                if trace is not None:
                    trace.append(energy(W, s))
        if not changed:
            return s

def show(*states):
    for r in range(5):
        print("    ".join("".join("#" if s[5 * r + c] > 0 else "." for c in range(5)) for s in states))

W = train(patterns)

damaged = patterns[0].copy()
damaged[rng.choice(25, 6, replace=False)] *= -1
print("stored T   damaged     recalled")
show(patterns[0], damaged, recall(W, damaged))
```

```output
stored T   damaged     recalled
#####    #.###    #####
..#..    .#...    ..#..
..#..    .###.    ..#..
..#..    .....    ..#..
..#..    ..#..    ..#..
```

Six of 25 cells were wrong, and the network repaired them.

```bench
id: hopfield-settle
title: Damage and recall
fallback: Flip cells of a stored pattern and watch the network settle.
```

## Reading the recall

The damaged T has six wrong cells, about a quarter. Each unit takes a vote from all the others, weighted by how they went together in the stored patterns, and the majority of correct cells outvotes the wrong ones.

## Why it matters

No list is searched: the memory is spread across all the weights, and many partial cues lead to it. Hopfield introduced the model in [1982](https://doi.org/10.1073/pnas.79.8.2554); it shared in the work honoured by the 2024 Nobel Prize in Physics. [[Modern Hopfield Networks and Attention]] connects it to Transformers.

## Practise

<details><summary>What happens if you start from the negative of a stored pattern?</summary>
It is stable too: flipping every unit leaves all the agreements unchanged.
</details>

## Key terms

* **Associative memory:** recall from a partial or noisy version of the content.
