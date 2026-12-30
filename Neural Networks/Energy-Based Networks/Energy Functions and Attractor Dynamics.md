A Hopfield network always stops. The reason is a single number, the **energy**, that no update can increase.

**You need:** [[Hopfield Networks]].

## Marbles in a landscape

Think of every possible state as a place on a hilly surface whose height is the energy. Updating a unit is a step downhill. Stored patterns are meant to be the bottoms of valleys, and recall is rolling into the nearest one.

## The energy

$$E(s) = -\tfrac12 \sum_{i,j} w_{ij}\, s_i s_j$$

It is low when units that are positively connected agree.

## Why it only goes down

Let unit i change by Δsᵢ, and let hᵢ = Σⱼ wᵢⱼ sⱼ be its input. With symmetric weights and no self-connections:

$$\Delta E = -\,\Delta s_i\, h_i$$

The update sets sᵢ to the sign of hᵢ, so Δsᵢ and hᵢ have the same sign, and ΔE ≤ 0. There are finitely many states, so the network must reach one where nothing changes: an **attractor**.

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

start = rng.choice([-1, 1], 25)
trace = [energy(W, start)]
end = recall(W, start, trace)
print("energy after each change:", np.round(trace, 2))
```

```output
energy after each change: [ -0.64  -1.28  -2.4   -3.36  -4.32  -5.76  -7.52  -9.28 -11.04]
```

## Attractors you did not store

```python
mix = np.sign(patterns.sum(0))                          # majority vote of the three letters
settled = recall(W, mix)
print("is the mixture stable?", np.array_equal(settled, mix))
print("is it one of the letters?", any(np.array_equal(settled, p) for p in patterns))
show(settled)
```

```output
is the mixture stable? True
is it one of the letters? False
#...#
.....
..#..
.....
#.#.#
```

Such **spurious states** are valleys the learning rule dug by accident.

## Reading the energies

The list falls at every change, from −0.64 to −11.04, and never rises. The mixture pattern is stable yet is none of the letters: a valley that was never intended. So a network that has settled has not necessarily remembered anything.

## Conditions matter

The argument needs symmetric weights and one-at-a-time updates. Update **all units at once** and the state can flip back and forth for ever:

```python
W2 = np.array([[0, -1], [-1, 0]])
s = np.array([1, 1])
for step in range(4):
    s = np.where(W2 @ s >= 0, 1, -1)
    print(s, end=" ")
```

```output
[-1 -1] [1 1] [-1 -1] [1 1]
```

## Practise

<details><summary>Does the network always reach the lowest energy?</summary>
No. It reaches the bottom of whichever valley it started in.
</details>

## Key terms

* **Attractor:** a state the dynamics move towards and stay in.
