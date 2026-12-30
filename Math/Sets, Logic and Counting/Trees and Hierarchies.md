A **tree** is a connected graph with no cycles. Starting at the **root**, each node has children, and nodes with none are **leaves**. There is exactly one route between any two nodes.

**You need:** [[Graphs and Networks]] and [[Exponents and Roots]].

## Shape

![A binary tree of depth 2: one root, two children and four leaves.](_figures/tree.svg)

A tree with n nodes has n − 1 edges. **Depth** counts edges from the root. A full binary tree of depth d has 2ᵈ leaves and 2ᵈ⁺¹ − 1 nodes.

## Why exactly one route

A tree has no loops. If there were two routes between two nodes, together they would form one. So following parents from any node leads to the root in one way only, which is what makes trees easy to search.

## Halving

Keep data sorted in a tree and each comparison throws away half of what is left.

```python
def search(sorted_list, target):
    low, high, looks = 0, len(sorted_list) - 1, 0
    while low <= high:
        middle = (low + high) // 2
        looks += 1
        if sorted_list[middle] == target:
            return looks
        if sorted_list[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return looks

for n in (1_000, 1_000_000, 1_000_000_000):
    print(f"{n:>13,} items: {search(range(n), 0)} looks")
```

```output
        1,000 items: 9 looks
    1,000,000 items: 19 looks
1,000,000,000 items: 29 looks
```

A thousand times more data costs about ten more steps. This relies on the tree being **balanced**: a lopsided one can be as slow as a list.

## Trees as programs

A tree stored as nested lists is read by a function that calls itself.

```python
tree = ("animal", [("bird", [("robin", []), ("penguin", [])]), ("fish", [("trout", [])])])

def show(node, depth=0):
    name, children = node
    print("  " * depth + name)
    for child in children:
        show(child, depth + 1)

show(tree)
```

```output
animal
  bird
    robin
    penguin
  fish
    trout
```

## In AI

* A **decision tree** asks one question per node and gives an answer at a leaf.
* **Game trees** branch on moves ([[Adversarial Search]]).
* **Nearest-neighbour indexes** split space with trees to avoid checking every point.

## Practise

<details><summary>How many nodes has a full binary tree of depth 4?</summary>
31, of which 16 are leaves.
</details>

## Key terms

* **Root, leaf:** the top node; a node with no children.
* **Balanced:** all branches of similar depth.
