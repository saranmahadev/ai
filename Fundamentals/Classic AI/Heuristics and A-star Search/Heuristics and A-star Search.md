A **heuristic** is an informed guess about how far you still are from the goal. **A\* search** combines the distance already travelled with that guess to choose which state to explore next, and it finds the shortest path while exploring far fewer states than blind search, as long as the guess never overestimates.

**You need:** [[Search]].

## A compass that is never too optimistic

Walking through a city to a landmark, you glance at it and prefer streets that lead in its direction. That glance is a heuristic. On a grid, a good one is the **Manhattan distance**: the number of steps you would need if there were no walls at all, `|Δrow| + |Δcolumn|`.

Three searches use the guess differently, and each one scores a state by a value it tries to keep small:

| Algorithm | Score of a state | Behaviour |
| --- | --- | --- |
| **BFS** | steps taken so far (`g`) | ignores the goal, explores in rings |
| **Greedy best-first** | the guess only (`h`) | rushes towards the goal, but can be fooled |
| **A\*** | steps so far plus the guess (`g + h`) | leans towards the goal while staying honest about cost |

A* is **optimal** when the heuristic is **admissible**, meaning it never claims the goal is farther than it really is. The Manhattan distance on a grid with unit steps qualifies, because walls can only make the trip longer.

## A* in code

```python
import heapq

MAZE = ["........#.",
        "..#.......",
        "........#.",
        ".S....##G.",
        "##.......#",
        "..#..#....",
        "##..#....."]
ROWS, COLS = len(MAZE), len(MAZE[0])
find = lambda ch: next((r, row.index(ch)) for r, row in enumerate(MAZE) if ch in row)
start, goal = find("S"), find("G")
manhattan = lambda cell: abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])

def best_first(score):
    frontier, best, explored = [(score(0, start), 0, start)], {start: 0}, 0
    while frontier:
        _, g, cell = heapq.heappop(frontier)
        explored += 1
        if cell == goal:
            return explored, g
        r, c = cell
        for n in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= n[0] < ROWS and 0 <= n[1] < COLS and MAZE[n[0]][n[1]] != "#" and g + 1 < best.get(n, 10**9):
                best[n] = g + 1
                heapq.heappush(frontier, (score(g + 1, n), g + 1, n))

for name, score in [("uniform (g)", lambda g, n: g),
                    ("greedy (h)", lambda g, n: manhattan(n)),
                    ("A* (g + h)", lambda g, n: g + manhattan(n))]:
    explored, cost = best_first(score)
    print(f"{name:12} explored {explored:2}, path cost {cost}")
```

```output
uniform (g)  explored 45, path cost 9
greedy (h)   explored 14, path cost 13
A* (g + h)   explored 21, path cost 9
```

The three algorithms are one function with three different scoring rules. Greedy looks at the fewest cells and pays for it with a path of 13 steps instead of 9.

## A worked example: three searches on scattered rocks

On the bench's "Scattered rocks" grid, the start and goal are 11 steps apart in a straight line but rocks force detours:

| Algorithm | Cells explored | Path length |
| --- | --- | --- |
| BFS | 109 | 15 (shortest) |
| A\* | 31 | 15 (shortest) |
| Greedy | 30 | 19 (**not** the shortest) |

A* found the same shortest path as BFS after exploring under a third as many cells. Greedy explored a little less again but took a 19-step route: fast and sloppy. The guess saves work, and *how* you use it decides whether the answer is still the best one.

## Bench

```bench
id: astar-vs-bfs
title: A guess that saves work: BFS, A* and greedy
fallback: A grid with rocks. A table compares breadth-first search, A* and greedy search on the same grid (cells explored and path length), and you can animate any one of them and draw walls.
```

**Try this**

1. With **Scattered rocks**, read the table. Which algorithm explores the fewest cells? Which gives the shortest path?
2. Animate greedy and watch where it rushes. Then animate A* on the same grid.
3. Switch to **Open field**. How big is the gap between BFS and A* when nothing is in the way?
4. Draw a wall right across the middle with one far-away gap. What does the guess do to help, or to mislead, greedy?

**What you should notice:** A* explores a narrow beam towards the goal. Greedy explores even less but can lose the shortest path. BFS explores everything nearby.

## Reading the score

For a cell 6 steps from the start and at least 5 from the goal, f is 11: no route through it can be shorter than 11. A* always opens the cell with the most promising such lower bound.

## Why it can be trusted

[[Why A-star Is Optimal]] proves that an admissible guess never costs you the shortest path, and shows how to invent good heuristics.

## Where it appears in AI

A* powers route finding in maps and games. The idea of scoring options with a cheap estimate reappears in modern systems: game programs use a learned model to score positions, and many machine-learning methods rely on cheap approximations to avoid exhaustive search. Optimisation, in the [[Math]] course, is closely related: finding the best option among many.

## Common pitfalls

* **A bad heuristic breaks the guarantee.** If the guess overestimates, A* may return a path that is not the shortest.
* **A heuristic must be cheap.** If computing it takes longer than the search it saves, it is no help.
* **Greedy is tempting and risky.** It is fast and sometimes wrong.
* **Guesses are problem-specific.** Manhattan distance suits grids and not much else.

## Quick check

<details><summary>1. What is the Manhattan distance between (2, 3) and (6, 1)?</summary>
|6 − 2| + |1 − 3| = 4 + 2 = 6.
</details>

<details><summary>2. What does it mean for a heuristic to be admissible?</summary>
It never overestimates the true remaining cost, so A* is guaranteed to find the shortest path.
</details>

<details><summary>3. Why can greedy search return a longer path than A*?</summary>
It looks only at the guessed distance to the goal and ignores the cost already paid, so it can commit to a poor route.
</details>

## Key terms

* **Heuristic:** a cheap, informed estimate of how far a state is from the goal.
* **Admissible heuristic:** one that never overestimates the true remaining cost.
* **Manhattan distance:** the steps needed on a grid if nothing blocked the way: |Δrow| + |Δcolumn|.
* **A*:** a search that picks states by steps so far plus the heuristic estimate.
* **Greedy best-first search:** a search that follows the heuristic alone.

## Related

[[Search]] · [[Planning]] · [[State and Representation]]
