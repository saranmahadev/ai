Long runs get interrupted. A **checkpoint** must hold everything needed to carry on as if nothing had happened, and **reproducibility** needs the sources of randomness pinned down.

**You need:** [[Random Numbers and Seeds]] and [[Debugging a Training Run]].

## What to save

Weights, **optimiser state**, schedule position, random-number generator states, data position, and the configuration.

## Why the optimiser state matters

Momentum and Adam remember past gradients. Restart without that memory and the next steps differ, sometimes with a visible jump in the loss. The random state decides which examples come next, so losing it changes the data order.

## Leave one out and see

```python
import copy
import numpy as np
data = np.random.default_rng(0).normal(size=(200, 3))
target = data @ np.array([2.0, -1.0, 0.5])

def train(state, steps):
    w, m, rng = state["w"], state["m"], state["rng"]
    for _ in range(steps):
        rows = rng.integers(0, 200, 8)
        g = data[rows].T @ (data[rows] @ w - target[rows]) / 8
        m = 0.9 * m + g                                    # momentum
        w = w - 0.02 * m
    return {"w": w, "m": m, "rng": rng}

start = lambda: {"w": np.zeros(3), "m": np.zeros(3), "rng": np.random.default_rng(1)}
straight = train(start(), 40)["w"]
saved = copy.deepcopy(train(start(), 20))

full = train(copy.deepcopy(saved), 20)["w"]
no_momentum = train({**copy.deepcopy(saved), "m": np.zeros(3)}, 20)["w"]
new_rng = train({**copy.deepcopy(saved), "rng": np.random.default_rng(1)}, 20)["w"]
for name, w in (("uninterrupted", straight), ("full checkpoint", full), ("momentum lost", no_momentum), ("generator reset", new_rng)):
    print(f"{name:16} {np.round(w, 4)}  identical: {np.array_equal(w, straight)}")
```

```output
uninterrupted    [ 1.786  -1.0227  0.5088]  identical: True
full checkpoint  [ 1.786  -1.0227  0.5088]  identical: True
momentum lost    [ 1.78   -0.9625  0.4594]  identical: False
generator reset  [ 1.775  -1.0125  0.4824]  identical: False
```

## Why exact repeats are hard

Floating-point addition depends on order, and parallel hardware may change the order:

```python
print((0.1 + 0.2) + 0.3 == 0.1 + (0.2 + 0.3))
```

```output
False
```

Frameworks offer deterministic modes, at some cost in speed ([PyTorch notes](https://pytorch.org/docs/stable/notes/randomness.html)). Record versions and hardware, and report results over several seeds.

## How often to save

Saving costs time; not saving risks lost work. For save time C and mean time between failures M, a good interval is about √(2CM) (Young, 1974).

```python
C, M = 2.0, 24 * 60.0                                     # minutes
print(f"save every {np.sqrt(2 * C * M):.0f} minutes")
```

```output
save every 76 minutes
```

```bench
id: checkpoint-interval
title: How often to save
fallback: Change the run length and the cost of saving and watch the total overhead.
```

Write to a new file and rename it when complete, so a crash during saving cannot destroy the last good checkpoint.

## Reading the interval

With a few minutes to save and a day or two between failures, the rule gives about 76 minutes. Saving more often wastes time writing; less often risks redoing more work. The formula is an approximation that assumes saving is quick compared with the time between failures.

## Practise

<details><summary>Is saving the weights alone enough to resume?</summary>
No: optimiser state, schedule, generators and data position also matter.
</details>

## Key terms

* **Checkpoint:** saved training state.
