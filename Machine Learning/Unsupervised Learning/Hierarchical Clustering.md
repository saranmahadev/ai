Start with every point alone and repeatedly merge the two closest groups. The record of merges is a tree, and cutting it anywhere gives a clustering.

**You need:** [[k-Means Clustering]] and [[Trees and Hierarchies]].

![A tree of merges: two close pairs join first, then the pairs join, and a far point joins last; a horizontal cut gives the clusters.](_figures/dendrogram.svg)

## Linkage

"Closest groups" needs a definition:

| Linkage | Distance between groups | Tendency |
| --- | --- | --- |
| single | nearest pair | long chains |
| complete | farthest pair | compact groups |
| average | mean of all pairs | in between |
| Ward | rise in squared error | round, even groups |

```python
import numpy as np
points = {"a": 0.0, "b": 1.0, "c": 4.0, "d": 5.5, "e": 12.0}

def agglomerate(linkage):
    groups = [[k] for k in points]
    while len(groups) > 1:
        dist = lambda g, h: linkage([abs(points[i] - points[j]) for i in g for j in h])
        g, h = min(((g, h) for i, g in enumerate(groups) for h in groups[i + 1:]), key=lambda p: dist(*p))
        print(f"  {''.join(g):4} + {''.join(h):4} at {dist(g, h):.2f}")
        groups = [x for x in groups if x not in (g, h)] + [g + h]

for name, f in (("single", min), ("complete", max)):
    print(name)
    agglomerate(f)
```

```output
single
  a    + b    at 1.00
  c    + d    at 1.50
  ab   + cd   at 3.00
  e    + abcd at 6.50
complete
  a    + b    at 1.00
  c    + d    at 1.50
  ab   + cd   at 5.50
  e    + abcd at 12.00
```

```bench
id: hierarchical-clustering
title: Cut the merge tree
fallback: Move the cut height and watch the clusters change.
```

## Reading the merge heights

Both linkages make the same merges in the same order, but at different heights: e joins at 6.5 under single linkage and 12 under complete. The height says how unlike the joined groups are, so a large jump suggests a good place to cut.

## Strengths and limits

Every k at once and any distance you like. But a merge is never undone, and storing all pairwise distances takes n² memory.

## Practise

<details><summary>Which linkage can follow a long, thin cluster?</summary>
Single linkage.
</details>

## Key terms

* **Dendrogram:** the tree of merges.
