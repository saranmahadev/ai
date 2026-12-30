Write a graph as a table with a 1 wherever two nodes are joined. That table is the **adjacency matrix**, and multiplying it by itself counts the routes through the graph.

**You need:** [[Graphs and Networks]] and [[Sums and Products]].

## The table

For edges A–B, A–C, B–C, C–D:

| | A | B | C | D |
| --- | --- | --- | --- | --- |
| A | 0 | 1 | 1 | 0 |
| B | 1 | 0 | 1 | 0 |
| C | 1 | 1 | 0 | 1 |
| D | 0 | 0 | 1 | 0 |

## Counting walks

A route of two steps from i to j goes through some middle node k. Both edges exist exactly when A[i][k] × A[k][j] = 1. Summing over k counts the routes, and that sum is the matrix product.

```python
A = [[0, 1, 1, 0],
     [1, 0, 1, 0],
     [1, 1, 0, 1],
     [0, 0, 1, 0]]

def times(X, Y):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*Y)] for row in X]

A2 = times(A, A)
for row in A2:
    print(row)
print("walks of length 3 from A to D:", times(A2, A)[0][3])
```

```output
[2, 1, 1, 1]
[1, 2, 1, 1]
[1, 1, 3, 0]
[1, 1, 0, 1]
walks of length 3 from A to D: 1
```

The diagonal of the square is each node's degree: the walks that go out and straight back. These are **walks**, which may revisit nodes.

## Reading the square

The entry for C with C is 3, its three neighbours, each giving one out-and-back walk. An entry off the diagonal counts the shared neighbours of two nodes.

## Passing messages

Multiply the matrix by a list with one number per node, and each node collects the sum of its neighbours' numbers.

```python
value = [1, 0, 0, 0]                 # something starts at A
for step in (1, 2, 3):
    value = [sum(a * v for a, v in zip(row, value)) for row in A]
    print(step, value)
```

```output
1 [0, 1, 1, 0]
2 [2, 1, 1, 1]
3 [2, 3, 4, 1]
```

Information spreads one edge per step. A graph neural network layer does this with learned weights and an averaging step, so k layers let a node hear from k edges away.

## Practise

<details><summary>What is the adjacency matrix of an undirected graph like, compared across its diagonal?</summary>
Symmetric.
</details>

## Key terms

* **Adjacency matrix:** a table of which pairs are joined.
* **Walk:** a route along edges that may repeat nodes.
