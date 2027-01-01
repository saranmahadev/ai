A graph network passes messages along edges. A **graph Transformer** lets every node attend to every node, and feeds the graph's structure in as a **bias** on the scores.

**You need:** [[Graph Neural Networks]] and [[ALiBi and Length Extrapolation]].

## Why a graph needs a bias

Attention alone treats nodes as a set: connected or not, they look the same. The edges are the information that makes it a graph, so they must be fed in somehow.

## Distance as a bias

```python
import numpy as np
edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (2, 6)]     # a ring with one branch
n = 7
dist = np.full((n, n), np.inf)
np.fill_diagonal(dist, 0)
for a, b in edges:
    dist[a, b] = dist[b, a] = 1
for k in range(n):                                                  # shortest paths
    dist = np.minimum(dist, dist[:, [k]] + dist[[k], :])
print("distances from node 0:", dist[0].astype(int).tolist())

def attention(bias_per_step):
    scores = -bias_per_step * dist                                  # equal content scores, to see the bias alone
    w = np.exp(scores)
    return w / w.sum(1, keepdims=True)

for b in (0.0, 1.0, 3.0):
    print(f"bias {b}: node 0 attends", np.round(attention(b)[0], 2).tolist())
```

```output
distances from node 0: [0, 1, 2, 3, 2, 1, 3]
bias 0.0: node 0 attends [0.14, 0.14, 0.14, 0.14, 0.14, 0.14, 0.14]
bias 1.0: node 0 attends [0.47, 0.17, 0.06, 0.02, 0.06, 0.17, 0.02]
bias 3.0: node 0 attends [0.91, 0.05, 0.0, 0.0, 0.0, 0.05, 0.0]
```

With no bias every node is equal; with a strong one, attention behaves like local message passing. A learned bias per distance lets the model choose.

```bench
id: graph-transformer-bias
title: Structure as bias
fallback: Change the distance penalty and see how far a node's attention reaches.
```

## Reading the three rows

Nodes 0 to 5 form a ring and node 6 hangs from node 2, so the farthest nodes from node 0 are 3, straight across, and 6, at the end of the branch: both three steps away. With no bias each node gets 1/7. At bias 1, half the weight stays on node 0 and neighbours get more than distant nodes. At 3 almost everything is local. Treating distance only as a penalty would be restrictive; learning a separate value per distance lets some heads prefer far nodes.

## Trade-off

Global attention avoids the need for many layers to cross a graph, but costs grow with the square of the number of nodes. [Graphormer](https://arxiv.org/abs/2106.05234) adds distance, degree and edge information in this way.

## Practise

<details><summary>Why does a plain Transformer on node features ignore the graph?</summary>
Attention treats the nodes as a set unless structure is supplied.
</details>

## Key terms

* **Structural encoding:** graph information given to the model as inputs or biases.
