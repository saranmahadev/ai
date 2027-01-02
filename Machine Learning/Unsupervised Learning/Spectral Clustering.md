Two rings, one inside the other. Any child sees two groups. k-means cuts them in half like a cake, because it looks for round heaps around a centre, and both rings have the same centre. **Spectral clustering** asks another question: who is **connected** to whom?

**You need:** [[k-Means Clustering]], [[Graphs and Networks]] and [[Eigenvalues and Eigenvectors]].

## From points to a network

Join each point to its nearest neighbours. Now there are no positions any more, only a network of friends. Inside a ring, you can walk from friend to friend all the way round. From one ring to the other there are few or no links.

A cluster is a set with many links inside, and few leading out. So we want to **cut the network** where it is thinnest.

## Hot and cold

How do you find the thin place? Trying all ways of cutting is hopeless. Here is a picture that leads to a method.

Give each point a temperature, and let warmth flow along the links. Within a group, temperatures soon become equal. Between groups with few links, a difference lasts for a long time. The pattern that **lasts longest** tells you the groups: one side warm, the other cold.

Patterns that keep their shape under a repeated operation are [[Eigenvalues and Eigenvectors|eigenvectors]]. The matrix that describes this flow is the **graph Laplacian**: the number of links of each point on the diagonal, minus the table of links.

$$L = D - A$$

Its eigenvectors with the **smallest** eigenvalues are the patterns that fade most slowly.

```python
import numpy as np
from sklearn.cluster import KMeans
rng = np.random.default_rng(0)
angle = rng.uniform(0, 2 * np.pi, 400)
radius = np.where(np.arange(400) < 200, 1.0, 2.2) + rng.normal(0, 0.1, 400)
X = np.column_stack([radius * np.cos(angle), radius * np.sin(angle)])
truth = (np.arange(400) >= 200).astype(int)

D = ((X[:, None] - X[None]) ** 2).sum(-1)
near = np.argsort(D, axis=1)[:, 1:9]                       # the 8 nearest neighbours of each point
A = np.zeros((400, 400)); A[np.arange(400)[:, None], near] = 1
A = np.maximum(A, A.T)
d = A.sum(1)
L = np.eye(400) - A / np.sqrt(d[:, None] * d[None])        # the Laplacian, evened out for busy points
values, vectors = np.linalg.eigh(L)

def agree(labels):
    return max(np.mean(labels == truth), np.mean(labels != truth))

new = vectors[:, :2] / np.linalg.norm(vectors[:, :2], axis=1, keepdims=True)
print("k-means on the points:       ", round(agree(KMeans(2, n_init=10, random_state=0).fit_predict(X)), 2))
print("k-means on two slow patterns:", round(agree(KMeans(2, n_init=10, random_state=0).fit_predict(new)), 2))
print("smallest eigenvalues:", np.abs(values[:5]).round(4))
```

```output
k-means on the points:        0.51
k-means on two slow patterns: 1.0
smallest eigenvalues: [0.     0.     0.0036 0.0043 0.0052]
```

The last step is plain k-means. But it works on **new coordinates**: for each point, its values in the slowest patterns. There the two rings have become two small heaps.

## How many groups?

Look at the eigenvalues. Each zero stands for a part of the network that is cut off completely. Here two are zero and the third isn't: two groups. In real data, stray links join the groups, and none but the first is exactly zero. Then you look for the largest jump. It's a hint that k-means never gives you.

## What it is good at

* Shapes of any kind, as long as the points in them hang together.
* Data that **is** a network from the start, such as friendships or links between pages.
* Anything for which you have only a table of similarities, and no coordinates.

## What decides the result

Everything hangs on the network. Too few neighbours, and a ring falls into pieces. Too many, and the links jump over the gap. Try several numbers, and see whether the groups remain.

The cost is the second point. The table of links has n² entries, and eigenvectors are dear to compute. Beyond some ten thousand points you need sparse tables and special solvers.

Compared with [[DBSCAN]]: both follow any shape. DBSCAN marks outliers and is quicker. Spectral clustering copes better with groups of different density, and wants to be told how many there are. For a good introduction see [von Luxburg's tutorial](https://arxiv.org/abs/0711.0189).

## Practise

<details><summary>The five smallest eigenvalues are 0, 0, 0, 0.3, 0.35. How many clusters do you try?</summary>
Three.
</details>

<details><summary>Why not simply use the separate pieces of the network as clusters?</summary>
If there are any, that works. But a single stray link joins two pieces into one. The slow patterns still show the thin place.
</details>

## Key terms

* **Similarity graph:** a network that links each point to those most like it.
* **Graph Laplacian:** the matrix that describes how things spread along the links.
* **Eigengap:** the jump in the eigenvalues that suggests how many groups there are.
