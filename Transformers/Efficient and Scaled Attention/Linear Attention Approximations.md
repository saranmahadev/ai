Attention is quadratic because of the softmax over a full table. Replace it with a feature map φ, and the multiplication can be **reordered** so the table is never built.

**You need:** [[Sparse and Local (Windowed) Attention]] and [[Matrix Multiplication]].

## Why order matters

Matrix multiplication can be bracketed either way with the same result, at very different cost. Multiplying keys by values first gives a small d × d summary of the whole sequence that each query then reads.

## The reordering

$$\underbrace{(\phi(Q)\,\phi(K)^\top)}_{n \times n}\,V \;=\; \phi(Q)\,\underbrace{(\phi(K)^\top V)}_{d \times d}$$

```python
import numpy as np
rng = np.random.default_rng(0)
n, d = 2000, 32
Q, K, V = rng.normal(size=(3, n, d))
phi = lambda z: np.where(z > 0, z + 1, np.exp(np.minimum(z, 0)))      # positive features (elu + 1)
q, k = phi(Q), phi(K)

table = q @ k.T
quadratic = table @ V / table.sum(1, keepdims=True)
linear = q @ (k.T @ V) / (q @ k.sum(0))[:, None]
print("same result:", np.allclose(quadratic, linear))
print(f"numbers in the middle matrix: {table.size:,} versus {d * d:,}")
```

```output
same result: True
numbers in the middle matrix: 4,000,000 versus 1,024
```

The two orders are exactly equal. The **approximation** is that this is no longer softmax attention: it cannot concentrate as sharply.

## Why softmax blocks the trick

The softmax is applied to the n × n table itself, so the table must exist. Without it, attention is a plain product and can be reordered, but it loses the ability to put almost all its weight on one token, which is often what a model needs to fetch a specific fact.

## Related work

Linear attention ([Katharopoulos and others, 2020](https://arxiv.org/abs/2006.16236)), Performer ([2020](https://arxiv.org/abs/2009.14794)), and state-space models such as Mamba ([2023](https://arxiv.org/abs/2312.00752)), which also process a sequence in linear time. Full attention, computed efficiently, remains the common choice.

## Practise

<details><summary>Why can softmax attention not be reordered this way?</summary>
The exponential of q·k does not split into a fixed-size product of a function of q and a function of k.
</details>

## Key terms

* **Feature map:** a function applied to queries and keys before multiplying.
