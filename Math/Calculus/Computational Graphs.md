Any calculation can be drawn as a graph: each node is one simple operation, and arrows carry values. Run it forwards to get the result, and backwards to get every derivative.

**You need:** [[Chain Rule]] and [[Graphs and Networks]].

## Break it into steps

L = (wx + b − y)²

![A graph of the loss: w and x are multiplied, b is added, y is subtracted and the result is squared, with forward values and backward gradients on each node.](_figures/graph.svg)

With w = 2, x = 3, b = 1 and y = 10: the product is 6, the sum 7, the difference −3, the square 9.

## Backwards

Start with ∂L/∂L = 1. Each node passes its incoming gradient on, multiplied by its **local** derivative.

| Operation | Gradient sent to each input |
| --- | --- |
| add | the incoming gradient, to both |
| subtract | unchanged to the first, negated to the second |
| multiply | incoming × the **other** input |
| square | incoming × 2 × input |

```python
w, x, b, y = 2.0, 3.0, 1.0, 10.0
# forward
m = w * x
s = m + b
d = s - y
L = d ** 2
# backward
dL = 1.0
dd = dL * 2 * d
ds = dd
dm, db = ds, ds
dw, dx = dm * x, dm * w
print(L, "| dL/dw", dw, "dL/db", db, "dL/dx", dx)
```

```output
9.0 | dL/dw -18.0 dL/db -6.0 dL/dx -12.0
```

Every value computed forwards is needed again going back, which is why training uses much more memory than prediction.

## Why the graph helps

Nobody has to derive the whole gradient at once. Each node knows its own small rule. Passing numbers backwards from node to node assembles the full derivative automatically.

## Forks add

If a value feeds two nodes, its gradient is the **sum** of what comes back from each. Forgetting to add is the classic bug.

## Why draw it

The rules are local: a node needs to know only its own derivative. Add a new operation with its rule and it works inside any graph. Software builds these graphs automatically ([[Automatic Differentiation]]).

## Practise

<details><summary>In c = a × a, what is dc/da by the rules?</summary>
The two inputs of the product each receive a, and they add: 2a.
</details>

## Key terms

* **Computational graph:** operations as nodes, values along edges.
* **Forward and backward pass:** computing values, then gradients.
