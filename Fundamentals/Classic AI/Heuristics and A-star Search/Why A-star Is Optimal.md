A* returns a cheapest path whenever its heuristic never overestimates. The proof is short, and it also tells you how to build good heuristics: solve an easier version of your problem.

**You need:** [[Heuristics and A-star Search]].

## The argument

Each state on the frontier has a score `f = g + h`: the cost so far plus the guess of what remains. Let the true cheapest cost to a goal be `C*`, and assume `h` is **admissible**, never more than the true remaining cost.

Suppose A* were about to finish with a worse path, of cost `C > C*`.

1. Some state `n` of a cheapest path is still waiting on the frontier.
2. It was reached the cheapest way, and `h(n)` does not overestimate, so `f(n) = g(n) + h(n) ≤ C*`.
3. The goal about to be returned has `h = 0`, so its score is `C`.
4. Since `f(n) ≤ C* < C`, state `n` has the smaller score, and A* would take it first.

That contradicts the assumption. So A* cannot finish with a worse path.

One detail matters in practice. If a program never revisits a state once expanded, admissibility is not quite enough: the heuristic should also be **consistent**, meaning `h(n) ≤ step cost + h(next)` for every move. Manhattan distance on a unit-cost grid is consistent.

## What an overestimate does

Here is a graph where the guess at `B` is too high (the true remaining cost from `B` is 1):

```python
import heapq

GRAPH = {"S": {"A": 1, "B": 2}, "A": {"G": 5}, "B": {"G": 1}, "G": {}}

def astar(h):
    frontier = [(h["S"], 0, ["S"])]
    while frontier:
        _, g, path = heapq.heappop(frontier)
        if path[-1] == "G":
            return g, " -> ".join(path)
        for n, step in GRAPH[path[-1]].items():
            heapq.heappush(frontier, (g + step + h[n], g + step, path + [n]))

print("admissible:  ", astar({"S": 2, "A": 4, "B": 1, "G": 0}))
print("overestimate:", astar({"S": 2, "A": 4, "B": 9, "G": 0}))
```

```output
admissible:   (3, 'S -> B -> G')
overestimate: (6, 'S -> A -> G')
```

The inflated guess made `B` look hopeless, so the cheaper route through it was never tried.

## Better guesses, less work

Among admissible heuristics, larger is better: a guess closer to the truth rules out more states. `h = 0` is admissible and turns A* into uniform-cost search.

A reliable way to invent one is to **relax** the problem, removing a rule, and use the exact cost of the easier version. The easier problem can only be cheaper, so it never overestimates.

| Problem | Rule removed | Heuristic |
| --- | --- | --- |
| Grid with walls | walls block movement | Manhattan distance |
| Road map | you must follow roads | straight-line distance |
| Sliding-tile puzzle | tiles cannot pass through each other | sum of each tile's distance from home |
| Sliding-tile puzzle | tiles must move to an adjacent gap | number of tiles out of place |

If you have several admissible heuristics, take the largest of them for each state: it is still admissible.

## Why the two errors differ

Guessing too low only costs effort: a route looks better than it is, gets explored, and is found wanting. Guessing too high costs correctness: a good route looks bad, is never explored, and nothing later reveals the mistake.

## The source

A* was published by Peter Hart, Nils Nilsson and Bertram Raphael in *A Formal Basis for the Heuristic Determination of Minimum Cost Paths* (1968), from the work on the Shakey robot at Stanford Research Institute.

## Quick check

<details><summary>Is half the Manhattan distance admissible? Is it a good idea?</summary>
It is admissible, since it is never more than the Manhattan distance. It is a worse heuristic: smaller guesses rule out fewer states.
</details>

## Key terms

* **Admissible:** never overestimating the remaining cost.
* **Consistent:** never dropping by more than the cost of the step taken.
* **Relaxed problem:** an easier version with a rule removed, used to build heuristics.
