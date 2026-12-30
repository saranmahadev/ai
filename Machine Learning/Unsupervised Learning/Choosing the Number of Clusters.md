The data rarely says how many groups it has. Two tools give evidence, not a verdict.

**You need:** [[k-Means Clustering]] and [[Describing Data]].

## Elbow and silhouette

J always falls as k grows, so look for where the fall slows. The **silhouette** of a point compares its mean distance to its own cluster (a) with that to the nearest other cluster (b): (b − a)/max(a, b), from −1 to 1.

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

D = np.linalg.norm(X[:, None] - X[None], axis=2)

def silhouette(group):
    total = []
    for i, g in enumerate(group):
        a = D[i][group == g].sum() / max((group == g).sum() - 1, 1)
        b = min(D[i][group == h].mean() for h in set(group.tolist()) - {g})
        total.append((b - a) / max(a, b))
    return float(np.mean(total))

for k in range(2, 7):
    group, _, J = min((kmeans(X, k, s) for s in range(10)), key=lambda r: r[2])
    print(f"k={k}  J {J:6.1f}  silhouette {silhouette(group):.3f}")
```

```output
k=2  J 1483.7  silhouette 0.478
k=3  J  378.4  silhouette 0.681
k=4  J  327.7  silhouette 0.563
k=5  J  282.5  silhouette 0.439
k=6  J  241.3  silhouette 0.334
```

```bench
id: choose-k
title: Where is the elbow?
fallback: Change k and compare the inertia curve and silhouette score.
```

## Reading the two columns

J drops sharply up to k = 3 (from 1484 to 378) and only gently after, and the silhouette peaks at 3 with 0.68. Two signals agree, which is as good as this evidence gets.

## Structure that is not there

k-means will happily cut uniform noise into pieces.

```python
noise = rng.uniform(0, 1, (300, 2))
D = np.linalg.norm(noise[:, None] - noise[None], axis=2)
group, _, _ = kmeans(noise, 4)
print("silhouette on pure noise:", round(silhouette(group), 2))
```

```output
silhouette on pure noise: 0.42
```

A middling score is possible with no clusters at all. Compare against random data.

## The real criterion

Are the clusters **useful**: stable when the data is resampled, interpretable, and able to support a decision?

## Practise

<details><summary>Why can J not be minimised over k?</summary>
It keeps falling until every point is its own cluster.
</details>

## Key terms

* **Silhouette:** how much better a point fits its cluster than the next.
