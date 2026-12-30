During generation, earlier tokens' **keys and values never change**. Store them, and each new token needs work only for itself.

**You need:** [[Decoder-Only Architectures]] and [[Multi-Query and Grouped-Query Attention]].

## What can be reused

To produce token 50, attention needs the new token's query and the keys and values of all earlier tokens. Those were computed at earlier steps, and causality guarantees that later tokens cannot change them.

## With and without

```python
import numpy as np
rng = np.random.default_rng(0)
d = 16
Wq, Wk, Wv = (rng.normal(0, 0.25, (d, d)) for _ in range(3))
x = rng.normal(size=(50, d))

def attend(q, K, V):
    s = q @ K.T / np.sqrt(d)
    a = np.exp(s - s.max())
    return a / a.sum() @ V

plain = [attend(x[t] @ Wq, x[:t + 1] @ Wk, x[:t + 1] @ Wv) for t in range(50)]   # recompute everything

K, V, cached = [], [], []
for t in range(50):
    K.append(x[t] @ Wk)                      # computed once, kept
    V.append(x[t] @ Wv)
    cached.append(attend(x[t] @ Wq, np.array(K), np.array(V)))

print("identical results:", np.allclose(plain, cached))
print("key projections computed:", sum(range(1, 51)), "without the cache,", 50, "with it")
```

```output
identical results: True
key projections computed: 1275 without the cache, 50 with it
```

## The price is memory

```python
def per_token_bytes(layers, kv_heads, head_dim, bytes_each=2):
    return 2 * layers * kv_heads * head_dim * bytes_each          # keys and values

size = per_token_bytes(32, 32, 128)                                # a 7-billion-parameter shape
print(f"{size / 1024:.0f} KiB per token; 4,096 tokens: {size * 4096 / 1e9:.1f} GB per conversation")
```

```output
512 KiB per token; 4,096 tokens: 2.1 GB per conversation
```

Cache memory, not arithmetic, often limits how many users one GPU can serve.

## Reading the counts

Without the cache, step n recomputes n projections, so 50 steps cost 1 + 2 + … + 50 = 1,275. With it, each step adds one: 50. The results are identical. The price is 512 KiB held for every token, 2.1 GB for a 4,096-token conversation.

## Two phases

Reading the prompt (**prefill**) processes many tokens at once and is limited by computation. Generating (**decode**) does one token per step and is limited by how fast weights and cache can be read from memory.

## Practise

<details><summary>Why is the first token slow and the rest steady?</summary>
The first needs the whole prompt processed; each later one needs a single token's work plus the cache.
</details>

## Key terms

* **KV cache:** stored keys and values of tokens already processed.
