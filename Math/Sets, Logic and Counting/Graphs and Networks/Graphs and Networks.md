A **graph** is a set of **nodes** joined by **edges**. Road maps, friendships, molecules, links between web pages and the operations inside a neural network all have this shape.

**You need:** [[Sets and Operations]] and [[Counting Rules]].

## Words

![Four nodes A, B, C and D with edges A to B, A to C, B to C and C to D.](_figures/graph.svg)

* Edges may be **directed** (one way) or **undirected**, and may carry **weights**.
* The **degree** of a node is the number of edges touching it.
* A **path** follows edges; a **cycle** returns to where it began.
* A graph is **connected** if every node can reach every other.

Each edge touches two nodes, so the degrees add to twice the number of edges.

## Model the question, not the picture

The same network can be drawn many ways. What matters is who is joined to whom, and whether direction or strength is part of that.

## In code

The usual form is an **adjacency list**, each node with its neighbours.

```python
edges = [("A", "B"), ("A", "C"), ("B", "C"), ("C", "D")]
graph = {}
for a, b in edges:
    graph.setdefault(a, []).append(b)
    graph.setdefault(b, []).append(a)

print(graph)
print({node: len(n) for node, n in graph.items()}, "sum:", sum(len(n) for n in graph.values()))
```

```output
{'A': ['B', 'C'], 'B': ['A', 'C'], 'C': ['A', 'B', 'D'], 'D': ['C']}
{'A': 2, 'B': 2, 'C': 3, 'D': 1} sum: 8
```

## Shortest path

**Breadth-first search** explores in rings: everything one step away, then two. The first time it reaches a node is by a shortest route.

```python
from collections import deque

def shortest(graph, start, goal):
    queue, came_from = deque([start]), {start: None}
    while queue:
        node = queue.popleft()
        if node == goal:
            path = []
            while node:
                path.append(node)
                node = came_from[node]
            return path[::-1]
        for nxt in graph[node]:
            if nxt not in came_from:
                came_from[nxt] = node
                queue.append(nxt)

print(shortest(graph, "A", "D"), shortest(graph, "D", "B"))
```

```output
['A', 'C', 'D'] ['D', 'C', 'B']
```

## Build your own

```bench
id: graph-builder
title: Build a graph
fallback: Add and remove edges between six nodes and see degrees, whether the graph is connected and the shortest path between two chosen nodes.
```

**Try this**

1. Remove the edge from C to D. What happens to "connected?"
2. Find an edge whose removal makes a shortest path longer but keeps the graph connected.

## Where it appears

A network's calculation is a directed graph with no cycles, which is what lets gradients be computed automatically ([[Automatic Differentiation]]). Knowledge graphs store facts as labelled edges. **Graph neural networks** update each node from its neighbours.

## Key terms

* **Degree:** edges at a node.
* **Adjacency list:** each node's neighbours.
* **Directed acyclic graph:** one-way edges and no cycles.
