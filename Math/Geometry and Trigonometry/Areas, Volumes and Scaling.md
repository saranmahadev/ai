Scale a shape by k and its lengths grow by k, its areas by k² and its volumes by k³. The same arithmetic tells you how the cost of a model grows when you make it wider or feed it more.

**You need:** [[Exponents and Roots]] and [[Coordinates and Distance]].

## The basic formulas

| Shape | Size |
| --- | --- |
| Rectangle | width × height |
| Triangle | half base × height |
| Circle | area πr², edge 2πr |
| Box | width × height × depth |
| Ball | volume 4πr³/3 |

## Powers of k

Double the side of a square and four copies of the original fit inside. Double a cube's side and eight fit. This holds for any shape.

## Why the big grows awkwardly

An elephant scaled from a mouse would have far more weight than its legs could carry, since weight grows with k³ and leg cross-section with k². Computing has the same surprise: a model twice as wide needs about four times the memory for its weights.

## The same law in computing

| Quantity | Grows like | Doubling gives |
| --- | --- | --- |
| Weights in a layer of width n to width n | n² | 4× |
| Pixels in a square image of side n | n² | 4× |
| Attention scores for a text of n tokens | n² | 4× |
| Plain multiplication of two n × n matrices | n³ | 8× |

```python
def cost(n):
    return {"weights": n * n, "matmul": n ** 3}

small, big = cost(512), cost(1024)
for name in small:
    print(f"{name:8} {small[name]:>13,} -> {big[name]:>13,}  x{big[name] // small[name]}")
```

```output
weights        262,144 ->     1,048,576  x4
matmul     134,217,728 -> 1,073,741,824  x8
```

## Finding the power from measurements

If cost ≈ c·nᵖ, then log cost = log c + p·log n, a straight line with slope p. Two measurements are enough for an estimate.

```python
from math import log
n1, t1, n2, t2 = 1000, 0.8, 4000, 12.9          # seconds, measured
print("power:", round(log(t2 / t1) / log(n2 / n1), 2))
```

```output
power: 2.01
```

A power near 2 says the work is quadratic.

## Practise

<details><summary>A square image goes from 224 to 448 pixels a side. How many times more pixels?</summary>
Four.
</details>

<details><summary>A ball's radius triples. What happens to its volume?</summary>
It grows 27-fold.
</details>

## Key terms

* **Scaling law:** how a quantity grows as a power of size.
* **Quadratic cost:** work that grows with the square of the input size.
