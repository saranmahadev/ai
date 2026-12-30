An **ablation** changes one thing and measures the difference. It is how you learn whether a regulariser is doing anything for your problem.

**You need:** [[Dropout]], [[Early Stopping and Ensembling Deep Nets]] and [[Comparing Models Honestly]].

## What an ablation answers

"We added dropout, weight decay and early stopping and it scored 0.95" says nothing about which one did the work, or whether any did.

## The setup

Two-class spirals with 15% of the training labels wrong, only 80 examples, and a network large enough to memorise them.

```python
import numpy as np

def spirals(n, rng, noise=0.0):
    y = rng.integers(0, 2, n)
    r = rng.uniform(0.1, 1, n)
    a = 3.5 * r + np.pi * y + rng.normal(0, 0.15, n)
    flip = rng.random(n) < noise
    return np.c_[r * np.cos(a), r * np.sin(a)], np.where(flip, 1 - y, y)

def run(seed, n=80, decay=0.0, drop=0.0, stop=4000):
    rng = np.random.default_rng(seed)
    X, y = spirals(n, rng, 0.15); T, t = spirals(2000, rng)
    sizes = [2, 100, 100, 1]
    W = [rng.normal(0, np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]
    B = [np.zeros(b) for b in sizes[1:]]
    for _ in range(stop):
        hs, masks = [X], []
        for i in range(2):
            h = np.maximum(hs[-1] @ W[i] + B[i], 0)
            m = (rng.random(h.shape) >= drop) / (1 - drop) if drop else 1.0
            masks.append(m); hs.append(h * m)
        p = 1 / (1 + np.exp(-np.clip(hs[-1] @ W[2] + B[2], -50, 50)))
        d = (p - y[:, None]) / n
        for i in (2, 1, 0):
            gW, gB = hs[i].T @ d, d.sum(0)
            if i:
                d = (d @ W[i].T) * (hs[i] > 0) * masks[i - 1]
            W[i] -= 0.1 * (gW + decay * W[i]); B[i] -= 0.1 * gB
    h = T
    for i in range(2):
        h = np.maximum(h @ W[i] + B[i], 0)
    return np.mean(((h @ W[2] + B[2])[:, 0] > 0) == t)
```

## Change one thing at a time

```python
settings = {"nothing": {}, "weight decay": {"decay": 0.01}, "dropout 0.3": {"drop": 0.3},
            "stop at 300 steps": {"stop": 300}, "four times the data": {"n": 320}}
for name, kw in settings.items():
    scores = [run(seed, **kw) for seed in range(5)]
    print(f"{name:20} test accuracy {np.mean(scores):.3f} ± {np.std(scores):.3f}")
```

```output
nothing              test accuracy 0.917 ± 0.058
weight decay         test accuracy 0.940 ± 0.043
dropout 0.3          test accuracy 0.944 ± 0.050
stop at 300 steps    test accuracy 0.957 ± 0.030
four times the data  test accuracy 0.987 ± 0.024
```

Read the spread before the means. Weight decay, dropout and early stopping each gain a few points, but less than the spread from seed to seed, so five runs cannot rank them. Four times the data is clearly the best.

## Reading the spreads

The first line is 0.917 ± 0.058: rerunning with another seed moves the score by several points. A gain of 2 or 3 points is inside that noise. More seeds narrow the uncertainty of each mean. Four times the data gives 0.987 ± 0.024, a gap large enough to believe.

## Rules for a fair ablation

* Same data, budget and seeds for every setting; several seeds.
* Choose settings on validation data, not test data (this demonstration skips that split for brevity).
* Give every method a comparable tuning effort.
* Report what did not help too.

## Practise

<details><summary>You change augmentation and the optimiser together and accuracy rises. What do you learn?</summary>
Not which change did it.
</details>

## Key terms

* **Ablation:** removing or adding one component to measure its effect.
