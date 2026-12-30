**k-means** splits points into k groups by repeating two steps: assign each point to its nearest centre, then move each centre to the mean of its points.

**You need:** [[Kinds of Learning]], [[Norms and Distance]] and [[Scaling and Normalisation]].

## Placing depots

Put k depots on a map, send each customer to the nearest, move each depot to the middle of its customers, and repeat. Customers change depot as the depots move, until nothing changes.

## What it minimises

$$J = \sum_i \|x_i - \mu_{c_i}\|^2$$

Assigning lowers J with the centres fixed; moving to the mean lowers it with the assignments fixed. So J never rises and the loop stops, but possibly at a **local** minimum.

```python
import numpy as np
rng = np.random.default_rng(0)
centres = np.array([[0, 0], [5, 0], [2.5, 4]])
X = np.vstack([rng.normal(c, 0.8, (100, 2)) for c in centres])

def kmeans(X, k, seed=0, rounds=100):
    r = np.random.default_rng(seed)
    C = X[r.choice(len(X), k, replace=False)]
    for _ in range(rounds):
        d = ((X[:, None] - C[None]) ** 2).sum(axis=2)
        group = d.argmin(axis=1)
        new = np.array([X[group == j].mean(axis=0) if np.any(group == j) else C[j] for j in range(k)])
        if np.allclose(new, C):
            break
        C = new
    return group, C, float(d.min(axis=1).sum())

for seed in range(6):
    group, C, J = kmeans(X, 3, seed)
    print(f"start {seed}: J = {J:6.1f}   sizes {np.bincount(group, minlength=3)}")
```

```output
start 0: J =  378.4   sizes [100  99 101]
start 1: J =  378.4   sizes [ 99 100 101]
start 2: J =  378.4   sizes [100  99 101]
start 3: J =  378.4   sizes [ 99 100 101]
start 4: J =  378.4   sizes [ 99 100 101]
start 5: J =  378.4   sizes [101  99 100]
```

These three groups are well separated, so every start finds the same answer. Harder data is not so kind.

```bench
id: kmeans-steps
title: Assign, move, repeat
fallback: Step through k-means and watch centres move; try different starting points.
```

## Starting well

**k-means++** (Arthur and Vassilvitskii, 2007) picks starting centres far apart, each chosen with probability proportional to its squared distance from the ones already taken. Run several starts and keep the lowest J.

## What it assumes

Round clusters of similar size. Long, curved or very unequal groups are cut wrongly.

```python
t = rng.uniform(0, 2 * np.pi, 400)
r = np.repeat([1.0, 4.0], 200) + rng.normal(0, 0.1, 400)
rings = np.c_[r * np.cos(t), r * np.sin(t)]
group, _, _ = kmeans(rings, 2)
truth = np.repeat([0, 1], 200)
print("agreement with the two rings:", round(float(max(np.mean(group == truth), np.mean(group != truth))), 2))
```

```output
agreement with the two rings: 0.54
```

Density-based methods such as **DBSCAN** (Ester and others, 1996) follow shapes and leave noise unassigned.

## Practise

<details><summary>What is J when k equals the number of distinct points?</summary>
Zero.
</details>

## Key terms

* **Inertia:** the sum of squared distances J.
* **Local minimum:** a solution no small change improves.
