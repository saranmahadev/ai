Heads can **share** keys and values. Queries stay separate, but there are fewer key–value sets to store and move.

**You need:** [[Multi-Head Attention]].

![Eight query heads, each with its own, share two key and value heads.](_figures/gqa.svg)

| Variant | Query heads | Key–value heads |
| --- | --- | --- |
| multi-head | 32 | 32 |
| grouped-query | 32 | 8 |
| multi-query | 32 | 1 |

```python
def cache_gb(kv_heads, tokens=4096, layers=80, head_dim=128):
    return 2 * layers * kv_heads * head_dim * 2 * tokens / 1e9

for name, heads in (("multi-head", 64), ("grouped, 8", 8), ("multi-query", 1)):
    print(f"{name:12} {cache_gb(heads):5.2f} GB of cache for 4,096 tokens")
```

```output
multi-head   10.74 GB of cache for 4,096 tokens
grouped, 8    1.34 GB of cache for 4,096 tokens
multi-query   0.17 GB of cache for 4,096 tokens
```

That is the shape of a 70-billion-parameter model (80 layers, 64 query heads).

## Why share keys and values, not queries

The cache holds only keys and values, and its size, and the time to read it, grow with the number of key heads. Queries are not stored, so keeping many of them costs nothing in the cache.

## Reading the cache sizes

From 64 key heads to 8 the cache falls eight times, from 10.74 to 1.34 GB; with one it is 0.17 GB. Grouped-query is the usual compromise: most of the memory saving of multi-query, with quality close to full multi-head.

## In code

Each key–value head is repeated for its group of query heads:

```python
import numpy as np
keys = np.zeros((8, 10, 64))                      # 8 key heads, 10 tokens
repeated = np.repeat(keys, 4, axis=0)             # each serves 4 query heads
print(keys.shape, "→", repeated.shape)
```

```output
(8, 10, 64) → (32, 10, 64)
```

Grouped-query attention keeps quality close to multi-head at much less memory ([Ainslie and others, 2023](https://arxiv.org/abs/2305.13245)); multi-query was proposed by [Shazeer (2019)](https://arxiv.org/abs/1911.02150).

## What it costs

Sharing is not free. Each key–value head now serves several query heads, so the heads in a group can no longer look for different things in different ways: they must agree on what to store. With one shared head, multi-query, the loss in quality is measurable and training can become less stable. Grouped-query with 4 or 8 groups is the usual compromise because it recovers most of that quality while keeping most of the memory saving.

The choice is also **baked into the weights**. You cannot switch a trained multi-head model to grouped-query for free; the key and value projections have to be merged and the model given further training to recover. Decide before the long training run, not after.

## Practise

<details><summary>Which gets smaller, the arithmetic or the memory traffic?</summary>
Mainly the memory stored and read for keys and values.
</details>

## Key terms

* **Grouped-query attention:** several query heads sharing one key–value head.
