Molecules, social networks and road maps are **graphs**: items and the links between them, with no fixed order or grid. A **graph neural network** updates each node from its neighbours, with the same weights everywhere.

**You need:** [[Why Depth Helps]] and [[Graphs and Networks]].

![A node gathers messages from its three neighbours and combines them with its own vector.](_figures/message.svg)

## Why ordinary networks do not fit

A graph has no first node and no left or right. Numbering the same molecule differently must not change the answer, so the way neighbours are combined has to ignore their order.

## Message passing

Each layer: every node **gathers** its neighbours' vectors, **combines** them without regard to order (sum, mean or maximum), and **transforms** the result. A popular form, the graph convolution ([Kipf and Welling, 2016](https://arxiv.org/abs/1609.02907)):

$$H' = \mathrm{ReLU}\big(\tilde A H W\big)$$

where Ã is the adjacency matrix with self-links, normalised.

## By hand

A path of three nodes, 1 – 2 – 3, each carrying one number, using a plain mean over itself and neighbours:

```python
import numpy as np
A = np.array([[1, 1, 0], [1, 1, 1], [0, 1, 1]], float)     # with self-links
A /= A.sum(1, keepdims=True)
h = np.array([6.0, 0.0, 0.0])
for layer in (1, 2, 3, 20):
    print(f"after {layer:2} layers:", np.round(np.linalg.matrix_power(A, layer) @ h, 2))
```

```output
after  1 layers: [3. 2. 0.]
after  2 layers: [2.5  1.67 1.  ]
after  3 layers: [2.08 1.72 1.33]
after 20 layers: [1.71 1.71 1.71]
```

Information spreads one hop per layer. With many layers every node ends up with the same value: **over-smoothing**.

```bench
id: gnn-aggregate
title: Pass messages
fallback: Change node values and apply rounds of neighbourhood averaging.
```

## Train one

120 nodes in three communities, each with a very noisy feature vector, and only **two labelled nodes per community**.

```python
import numpy as np

def run(depth, use_graph, seed):
    rng = np.random.default_rng(seed)
    y = np.repeat([0, 1, 2], 40)
    link = rng.random((120, 120)) < np.where(y[:, None] == y[None], 0.15, 0.01)
    A = np.triu(link, 1)
    A = A + A.T + np.eye(120)                              # symmetric, with self-links
    d = 1 / np.sqrt(A.sum(1))
    A = A * d[:, None] * d[None] if use_graph else np.eye(120)
    X = np.eye(3)[y] + rng.normal(0, 1.5, (120, 3))        # weak clue in each node
    labelled = np.concatenate([rng.choice(np.where(y == c)[0], 2, replace=False) for c in range(3)])
    sizes = [3] + [16] * (depth - 1) + [3]
    W = [rng.normal(0, np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]
    for step in range(300):
        H = [X]
        for i, w in enumerate(W):
            Z = A @ H[-1] @ w
            H.append(Z if i == depth - 1 else np.maximum(Z, 0))
        P = np.exp(H[-1] - H[-1].max(1, keepdims=True))
        P /= P.sum(1, keepdims=True)
        D = np.zeros_like(P)
        D[labelled] = (P[labelled] - np.eye(3)[y[labelled]]) / len(labelled)
        for i in range(depth - 1, -1, -1):
            g = (A @ H[i]).T @ D
            if i:
                D = (A.T @ (D @ W[i].T)) * (H[i] > 0)
            W[i] -= 0.2 * g
    rest = np.setdiff1d(np.arange(120), labelled)
    return np.mean(H[-1][rest].argmax(1) == y[rest])

mean = lambda depth, graph: np.mean([run(depth, graph, s) for s in range(10)])
print(f"ignoring links:   {mean(2, False):.2f}")
for depth in (1, 2, 4, 8):
    print(f"graph, {depth} layers:  {mean(depth, True):.2f}")
```

```output
ignoring links:   0.40
graph, 1 layers:  0.69
graph, 2 layers:  0.88
graph, 4 layers:  0.97
graph, 8 layers:  0.85
```

Using the links helps enormously. Accuracy rises up to four layers and falls at eight, where neighbourhoods start to blur the communities together.

## Reading the depths

Ignoring links, accuracy is 0.40, little better than one in three. One layer gives 0.69, four give 0.97, eight drop to 0.85. Depth here means how far information travels, and past a point every node has heard from nearly everyone and they start to look alike.

## Variants and uses

[Graph attention](https://arxiv.org/abs/1710.10903) learns how much each neighbour counts, and [GraphSAGE](https://arxiv.org/abs/1706.02216) samples neighbours for huge graphs. Tasks: label nodes, predict missing links, or pool everything to classify a whole molecule. A Transformer can be read as a GNN on a fully connected graph.

## Practise

<details><summary>Why must the combination ignore order?</summary>
Neighbours have no natural order; the same graph numbered differently must give the same answer.
</details>

## Key terms

* **Message passing:** updating nodes from their neighbours.
* **Over-smoothing:** node vectors becoming indistinguishable with depth.
