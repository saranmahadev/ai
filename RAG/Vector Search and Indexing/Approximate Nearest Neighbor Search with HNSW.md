Link each vector to some of its neighbours, then **walk the graph** towards the question. Only a small part of the collection is examined.

**You need:** [[Exact Nearest Neighbor Search]].

![Sparse top layer with long links; dense bottom layer with short links; search descends from one to the other.](_figures/hnsw.svg)

## The idea

Think of finding a house by asking directions: at each step you move to the neighbour closest to the destination. That is fast, but can end on a street where every neighbour is further away although the house is elsewhere. Keeping a **shortlist** of several promising places, not only the best one, lets the search back out of such dead ends.

## A dead end, step by step

![Five points and a query. From A, the closer neighbour B leads nowhere, while the farther neighbour C leads on to D and E, beside the query.](_figures/dead-end.svg)

```python
import numpy as np

points = {"A": (0, 0), "B": (5, 0), "C": (3, 4), "D": (7, 5), "E": (10, 1)}
links = {"A": "BC", "B": "A", "C": "AD", "D": "CE", "E": "D"}
query = (10, 0)
away = lambda name: round(float(np.hypot(points[name][0] - query[0], points[name][1] - query[1])), 1)

for ef in (1, 2):
    seen, frontier, best = {"A"}, ["A"], ["A"]
    print(f"ef = {ef}")
    while frontier:
        node = min(frontier, key=away)
        frontier.remove(node)
        if len(best) >= ef and away(node) > away(best[-1]):
            break
        for n in links[node]:
            if n not in seen:
                seen.add(n)
                if len(best) < ef or away(n) < away(best[-1]):
                    frontier.append(n)
                    best = sorted(best + [n], key=away)[:ef]
        print(f"  visit {node}: shortlist", {b: away(b) for b in best})
    print("  answer:", best[0])
```

```output
ef = 1
  visit A: shortlist {'B': 5.0}
  visit B: shortlist {'B': 5.0}
  answer: B
ef = 2
  visit A: shortlist {'B': 5.0, 'C': 8.1}
  visit B: shortlist {'B': 5.0, 'C': 8.1}
  visit C: shortlist {'B': 5.0, 'D': 5.8}
  visit D: shortlist {'E': 1.0, 'B': 5.0}
  visit E: shortlist {'E': 1.0, 'B': 5.0}
  answer: E
```

With a shortlist of one, the search moves to B because it is closer than anything else in reach, forgets C, and stops: B has no neighbour it has not seen. With a shortlist of two, C is remembered even though it looked worse, and it is the way through to E, the true nearest point. A longer shortlist is the willingness to follow a path that does not look best yet.

## Greedy search with a shortlist

A one-layer version, built and measured. `ef` is the size of the shortlist kept while searching:

```python
import heapq
import numpy as np
rng = np.random.default_rng(0)
centres = rng.normal(size=(200, 32))
X = centres[rng.integers(200, size=20_000)] + 0.7 * rng.normal(size=(20_000, 32))
Q = centres[rng.integers(200, size=100)] + 0.7 * rng.normal(size=(100, 32))
X /= np.linalg.norm(X, axis=1, keepdims=True)
Q /= np.linalg.norm(Q, axis=1, keepdims=True)
truth = [set(np.argsort(-X @ q)[:10]) for q in Q]                   # exact top 10

neighbours = [set() for _ in range(len(X))]
for start in range(0, len(X), 2000):                                  # link each vector to 12 near ones
    sims = X[start:start + 2000] @ X.T
    for i, row in enumerate(np.argsort(-sims, 1)[:, 1:13], start):
        neighbours[i].update(row.tolist())
        for j in row:
            neighbours[j].add(i)
for i in range(len(X)):                                               # a few long-range links
    j = int(rng.integers(len(X)))
    neighbours[i].add(j); neighbours[j].add(i)

def search(q, ef, start=0):
    seen = {start}
    s = float(X[start] @ q)
    frontier, best = [(-s, start)], [(s, start)]
    while frontier:
        neg, node = heapq.heappop(frontier)
        if len(best) >= ef and -neg < best[0][0]:
            break                                                     # nothing closer left to explore
        new = [n for n in neighbours[node] if n not in seen]
        seen.update(new)
        for n, sim in zip(new, X[new] @ q):
            if len(best) < ef or sim > best[0][0]:
                heapq.heappush(frontier, (-sim, n))
                heapq.heappush(best, (float(sim), n))
                if len(best) > ef:
                    heapq.heappop(best)
    return [n for _, n in sorted(best, reverse=True)[:10]], len(seen)

print("  ef  recall@10  vectors compared")
for ef in (10, 20, 50, 100, 200):
    results = [search(q, ef) for q in Q]
    recall = np.mean([len(t & set(r)) / 10 for t, (r, _) in zip(truth, results)])
    print(f"{ef:4}  {recall:9.0%}  {np.mean([c for _, c in results]):10.0f} of {len(X)}")
```

```output
  ef  recall@10  vectors compared
  10        33%         203 of 20000
  20        52%         300 of 20000
  50        79%         468 of 20000
 100        95%         675 of 20000
 200        99%        1184 of 20000
```

That table is the trade-off every vector index offers: more search effort, better recall.

```bench
id: hnsw-greedy-search
title: Walk towards the query
fallback: Step through a greedy search over a graph of points.
```

## Reading the table

With a shortlist of 10, about 200 of 20,000 vectors are compared (1%) and only a third of the true neighbours are found. At 100, about 3% are compared and 95% found. At 200, 99% for 6%. Each further point of recall costs more than the last, and there is no setting that is right for everyone: pick the smallest `ef` that meets your recall target on your own data. `ef` can be changed at query time; the number of links per vector is fixed when the graph is built.

## The H

**Hierarchical** NSW adds sparser upper layers with long links, to jump near the target before refining ([Malkov and Yashunin, 2016](https://arxiv.org/abs/1603.09320)). The costs: memory for the links, slow building, and awkward deletions.

## Where it struggles

* **Filtered search.** "Nearest, but only documents from 2025" can leave the walk among points that fail the filter, so recall drops. Check how your index handles filters ([[Metadata Filtering and Hybrid Indexes]]).
* **Many deletions.** Removed points are often only marked, and keep costing time until the index is rebuilt.
* **Silent loss.** A missed neighbour raises no error. Keep a set of queries with exact answers and measure recall again as the data grows.

## Practise

<details><summary>Why add long-range links?</summary>
With only near neighbours the walk crawls, and can be trapped in one cluster.
</details>

## Key terms

* **ef:** how many candidates the search keeps; the knob for recall against speed.
