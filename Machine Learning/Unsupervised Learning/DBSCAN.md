k-means looks for round groups and puts every point in one. **DBSCAN** looks for **crowds**: places where points are packed together, whatever their shape. Points that belong to no crowd are left alone.

**You need:** [[k-Means Clustering]] and [[Choosing the Number of Clusters]].

## What a crowd is

Two settings define it:

* **eps**: how close counts as near;
* **min_samples**: how many near neighbours make a crowd.

A point with enough neighbours within eps is a **core** point. Start at any core point and add all its neighbours. Where a neighbour is core too, add *its* neighbours, and so on, like a rumour going through a party. When it stops, that is one cluster. Points that nobody reached are **noise**.

![Core points reach each other in a chain and form a cluster; a point at its edge is reached but reaches no one; a far point is noise.](_figures/dbscan.svg)

You never say how many clusters there are. The data decides.

## Two crescents and some litter

```python
import numpy as np
from sklearn.datasets import make_moons
from sklearn.cluster import KMeans, DBSCAN
from sklearn.metrics import adjusted_rand_score

X, y = make_moons(400, noise=0.06, random_state=0)                 # two interlocking crescents
r = np.random.default_rng(0)
X = np.r_[X, r.uniform([-2, -1.5], [3, 2], (20, 2))]               # twenty stray points
y = np.r_[y, [-1] * 20]

print(f"k-means, told there are 2: agreement {adjusted_rand_score(y, KMeans(2, n_init=10, random_state=0).fit_predict(X)):.2f}")
for eps in (0.05, 0.10, 0.15, 0.20, 0.30):
    found = DBSCAN(eps=eps, min_samples=5).fit_predict(X)          # -1 means noise
    print(f"DBSCAN, eps {eps:.2f}: {len(set(found) - {-1}):2} clusters, {np.sum(found == -1):3} noise, agreement {adjusted_rand_score(y, found):.2f}")
```

```output
k-means, told there are 2: agreement 0.23
DBSCAN, eps 0.05: 29 clusters, 231 noise, agreement -0.02
DBSCAN, eps 0.10:  4 clusters,  28 noise, agreement 0.74
DBSCAN, eps 0.15:  2 clusters,  18 noise, agreement 0.99
DBSCAN, eps 0.20:  2 clusters,  16 noise, agreement 0.98
DBSCAN, eps 0.30:  1 clusters,  15 noise, agreement 0.11
```

(Agreement is 1 for the true grouping and about 0 for a random one.) k-means cuts straight across both crescents, because it only knows distance to a centre. At the right eps, DBSCAN follows the curves and sets the litter aside.

## The setting that matters

The table also shows the price. At 0.05 the crescents shatter into 29 crumbs. At 0.30 a few points bridge the gap and everything becomes one. The useful range is narrow, and a wrong eps gives nonsense without complaint.

Let the data suggest it. For each point, measure the distance to its 5th nearest neighbour, and sort:

```python
from sklearn.neighbors import NearestNeighbors
gap = np.sort(NearestNeighbors(n_neighbors=6).fit(X).kneighbors(X)[0][:, 5])     # the first neighbour is the point itself
for share in (0.5, 0.8, 0.9, 0.95, 0.99):
    print(f"{share:.0%} of points have 5 neighbours within {gap[int(share * len(gap)) - 1]:.2f}")
```

```output
50% of points have 5 neighbours within 0.07
80% of points have 5 neighbours within 0.10
90% of points have 5 neighbours within 0.12
95% of points have 5 neighbours within 0.17
99% of points have 5 neighbours within 1.17
```

The numbers rise gently and then leap: most points live in crowds, and the last few per cent do not. Choose eps just before the leap. Here that is about 0.13 to 0.17, which agrees with the table above.

## Where it fails

* **Crowds of different density.** One eps cannot suit both a city and a village. Set for the city, the village is noise; set for the village, two cities merge. **HDBSCAN** ([2013](https://doi.org/10.1007/978-3-642-37456-2_14)) tries all densities and keeps the clusters that persist. Try it first if you are unsure.
* **Many features.** With dozens of columns, all distances become alike and "near" loses its meaning ([[The Curse of Dimensionality]]). Reduce the number of columns first.
* **Unscaled features.** If one column is in rupees and another in years, eps measures only rupees ([[Scaling and Normalisation]]).

## Choosing between them

| You have | Use |
| --- | --- |
| roundish groups, and need every point assigned | k-means |
| odd shapes, stray points, no idea how many | DBSCAN |
| the same, with uneven density | HDBSCAN |
| a wish to see groups within groups | [[Hierarchical Clustering]] |

It suits maps especially well: clusters of accidents, shops or sightings really are crowds on a plane, and eps is a distance in metres that you can explain.

From Ester, Kriegel, Sander and Xu (1996). A [2017 review](https://doi.org/10.1145/3068335) by some of the same authors discusses choosing the settings.

## Practise

<details><summary>DBSCAN labels 70% of your points as noise. What would you change?</summary>
eps is probably too small, or the features are badly scaled. Look at the sorted distances before changing anything else.
</details>

<details><summary>Can noise points be useful?</summary>
Yes. They are the points unlike all others, which is one way to find anomalies.
</details>

## Key terms

* **Core point:** a point with enough neighbours within eps.
* **Density-based clustering:** grouping points by where they are packed together.
