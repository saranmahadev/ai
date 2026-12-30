**Uniform-cost search** finds the cheapest path when steps cost different amounts, by always expanding the cheapest route so far. **Iterative deepening** repeats a depth-limited depth-first search with a growing limit, getting the shortest path using very little memory.

**You need:** [[Search]].

## Fewest steps is not cheapest

Breadth-first search counts steps. If steps have different costs, the route with the fewest steps may be far from the cheapest. Uniform-cost search keeps the frontier sorted by the cost so far and always takes the cheapest. It is the same idea as Edsger Dijkstra's shortest-path algorithm of 1959.

```python
import heapq

ROADS = {"home": {"ring road": 4, "high street": 2},
         "high street": {"market": 2, "office": 9},
         "ring road": {"office": 5},
         "market": {"office": 3},
         "office": {}}

def uniform_cost(start, goal):
    frontier = [(0, [start])]
    done = set()
    while frontier:
        cost, path = heapq.heappop(frontier)
        here = path[-1]
        if here == goal:
            return cost, path
        if here not in done:
            done.add(here)
            for there, step in ROADS[here].items():
                heapq.heappush(frontier, (cost + step, path + [there]))

print(uniform_cost("home", "office"))
```

```output
(7, ['home', 'high street', 'market', 'office'])
```

The winning route has three steps, although two-step routes exist. Note that the goal is accepted when it is **taken from** the frontier, not when first seen: the first route found to the office may not be the cheapest. This needs step costs that are never negative.

## Why the first sight of the goal can mislead

A direct expensive road may reveal the office early, while a cheaper route through two side streets is still half explored. Waiting until the office is the cheapest item on the frontier gives those routes their chance.

## Memory is usually what runs out

Breadth-first search stores a whole ring of states. With 10 moves from each state, the ring 10 steps out holds ten billion. Depth-first stores only the current route but gives no shortest path.

Iterative deepening runs depth-first to depth 1, then from scratch to depth 2, then 3, and so on. The first time it finds the goal, no shorter route exists.

Repeating the work sounds wasteful, but it is not, because the deepest level dwarfs all the earlier ones:

```python
b, d = 10, 8
once = sum(b ** level for level in range(d + 1))
repeated = sum(sum(b ** level for level in range(limit + 1)) for limit in range(d + 1))
print(f"search once:       {once:,} states")
print(f"iterative deepening: {repeated:,} states ({repeated / once:.2f} times as many)")
```

```output
search once:       111,111,111 states
iterative deepening: 123,456,789 states (1.11 times as many)
```

About 11% more work, for memory that grows with the depth instead of exponentially. Richard Korf analysed this in 1985. Game programs use the same trick so that they always have an answer ready when time runs out.

## Choosing

| Need | Use |
| --- | --- |
| Fewest steps, small space | breadth-first |
| Cheapest path, unequal costs | uniform-cost |
| Shortest path, huge space, little memory | iterative deepening |
| Any solution, deep space | depth-first |
| A good estimate of the remaining distance | [[Heuristics and A-star Search]] |

## Sources

* Richard Korf, *Depth-first iterative-deepening: An optimal admissible tree search*, Artificial Intelligence, 1985.

## Key terms

* **Uniform-cost search:** expanding the cheapest path so far first.
* **Iterative deepening:** depth-first search repeated with an increasing depth limit.
