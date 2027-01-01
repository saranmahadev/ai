A longer context lets a model read a whole contract or code base at once. Two things grow with it: the **work** of attention and the **memory** for its cache.

**You need:** [[Sparse and Local (Windowed) Attention]] and [[IO-Aware Attention Computation]].

*Last reviewed January 2027.*

## Why length is expensive

In attention every token looks at every earlier one. Twice the text means four times the pairs. The cache grows only in step with the length, but it is held in fast memory for as long as the conversation lasts.

## Work grows with the square

```python
d = 128
for n in (1_000, 8_000, 128_000, 1_000_000):
    print(f"{n:>9,} tokens: {n * n / 1e9:8.3f} billion pairs, {2 * n * n * d:.1e} operations per head")
```

```output
    1,000 tokens:    0.001 billion pairs, 2.6e+08 operations per head
    8,000 tokens:    0.064 billion pairs, 1.6e+10 operations per head
  128,000 tokens:   16.384 billion pairs, 4.2e+12 operations per head
1,000,000 tokens: 1000.000 billion pairs, 2.6e+14 operations per head
```

## Memory for the cache

While generating, the keys and values of every earlier token are kept ([[KV-Caching for Autoregressive Inference]]). With the shape of Llama 2 70B (80 layers, 8 key-value heads of size 128, 16-bit):

```python
per_token = 2 * 80 * 8 * 128 * 2                # keys and values × layers × heads × size × bytes
for n in (4_000, 32_000, 128_000):
    print(f"{n:>7,} tokens: {per_token * n / 1e9:5.1f} GB for one conversation")
```

```output
  4,000 tokens:   1.3 GB for one conversation
 32,000 tokens:  10.5 GB for one conversation
128,000 tokens:  41.9 GB for one conversation
```

This often limits how many users a server can handle before arithmetic does.

## The remedies

| Problem | Remedy |
| --- | --- |
| speed of exact attention | [[IO-Aware Attention Computation|FlashAttention]] |
| too many pairs | windows and sparse patterns, mixed with a few full layers |
| cache size | [[Multi-Query and Grouped-Query Attention]], compressed caches ([[Multi-Head Latent Attention]]) |
| one device is not enough | split the sequence across devices ([Ring Attention](https://arxiv.org/abs/2310.01889)) |
| cost growing at all | [[State-Space Models and Mamba]], usually mixed with some attention ([[Hybrid Attention]]) |

## Reading the figures

From 1,000 to 128,000 tokens the length grows 128-fold and the pairs about 16,000-fold. The cache at 128,000 tokens is 41.9 GB for **one** conversation, at about 0.33 MB per token in this shape, so an 80 GB accelerator already holding model weights could serve very few such users at once. This is why long requests are often priced higher.

## Accepting is not using

In 2025 a limit of 128,000 tokens was common. In the second half of 2026 more than half of new open models [accepted over a million](https://magazine.sebastianraschka.com/p/the-state-of-llms-2026). A model that takes a million tokens does not necessarily use them all well. Test that separately: [[Context Rot and Lost-in-the-Middle Effects]].

## Practise

<details><summary>Why does doubling the context quadruple attention work but only double the cache?</summary>
Every pair is scored, but only one key and value is stored per token.
</details>

## Key terms

* **Context window:** the number of tokens a model can read at once.
