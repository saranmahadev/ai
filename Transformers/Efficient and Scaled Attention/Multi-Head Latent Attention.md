Long conversations fill a model's memory with keys and values. Sharing them between heads saves space and costs some quality. **Multi-head latent attention** saves more by storing one small **summary** per word and rebuilding each head's keys and values from it.

**You need:** [[Multi-Query and Grouped-Query Attention]] and [[KV-Caching for Autoregressive Inference]].

*Last reviewed January 2027.*

## What is being stored

To write the next word, a model looks back at all earlier ones. So that it need not recompute them, each layer keeps a **key** and a **value** for every earlier word and every head. That is the KV cache. In a long conversation it can outgrow the model itself.

[[Multi-Query and Grouped-Query Attention|Grouped-query attention]] makes heads share keys and values. It works, and the heads lose some of their independence.

Latent attention, introduced with [DeepSeek-V2](https://arxiv.org/abs/2405.04434) (2024), asks a different question. All those keys and values of one word were computed from the **same** vector. Surely they repeat themselves a great deal. Can we store something smaller that they can all be computed from?

## Compress, store, expand

1. Squeeze each word's vector down to a short one, the **latent**. Store only that.
2. When attending, each head expands the latent into its own key and its own value, with its own matrix.

Every head keeps a view of its own. Only the storage is shared.

Here is the arithmetic for one layer, with DeepSeek-V2's published sizes: 128 heads of width 128, a latent of 512, and a little extra for position.

```python
heads, width, latent, position = 128, 128, 512, 64
options = {"every head its own":  2 * heads * width,
           "8 shared heads":      2 * 8 * width,
           "latent attention":    latent + position}
full = options["every head its own"]
layers, tokens = 60, 128_000
for name, numbers in options.items():
    gb = numbers * layers * tokens * 2 / 1e9                     # 2 bytes each
    print(f"{name:20} {numbers:6,} numbers per word   {numbers / full:6.1%}   {gb:6.1f} GB for 128,000 words")
```

```output
every head its own   32,768 numbers per word   100.0%    503.3 GB for 128,000 words
8 shared heads        2,048 numbers per word     6.2%     31.5 GB for 128,000 words
latent attention        576 numbers per word     1.8%      8.8 GB for 128,000 words
```

Under 2% of the original, and less than a third of what 8 shared heads need. The paper also reports that in its tests, latent attention matched or beat full multi-head attention, while grouped-query attention did slightly worse. Those are the authors' results at their scale.

## It costs no extra time, with a trick

Expanding every stored word at every step would be slow. But expansion is a matrix multiplication, and so is what follows it. Two matrices applied one after the other can be multiplied together **once**, in advance. Then the query meets the latent directly, and nothing is ever expanded:

```python
import numpy as np
r = np.random.default_rng(0)
latents = r.normal(size=(1000, 64))                               # 1,000 stored words
expand = r.normal(size=(64, 128))                                 # latent → key, for one head
query = r.normal(size=128)

slow = (latents @ expand) @ query                                 # rebuild 1,000 keys, then compare
fast = latents @ (expand @ query)                                 # shrink the query instead
print("same scores:", np.allclose(slow, fast))
```

```output
same scores: True
```

## Why position needs its own slot

There is one complication. Modern models mark position by **rotating** keys and queries ([[Relative Position and RoPE]]). The rotation differs for every word, and it sits between the two matrices, so they can no longer be merged.

The solution is a split. Most of each key comes from the latent and carries no position. A small separate piece, the 64 numbers above, carries the rotation and is stored as it is.

## Choosing

| | Grouped-query | Latent |
| --- | --- | --- |
| Simple to build and supported everywhere | yes | less so |
| Cache size | small | smaller |
| Most used in | small and medium models | the largest models |

By one [count of 2026's open models](https://magazine.sebastianraschka.com/p/the-state-of-llms-2026), that is just how the field has divided. For a large provider serving hundreds of long conversations at once, every cache is multiplied by the number of users, and the saving pays for the trouble.

If you **use** models rather than build them, the lesson is practical: when you compare two for long documents, compare the cache as well as the size of the weights.

## Practise

<details><summary>Grouped-query and latent attention both shrink the cache. What does each give up?</summary>
Grouped-query: heads share keys and values, so they can look for fewer different things. Latent: each word's keys and values must fit through a narrow summary.
</details>

<details><summary>Why can the two matrices be merged only for the part without position?</summary>
The rotation depends on the word's position and comes between them, so there is no single product that works for all words.
</details>

## Key terms

* **Latent vector:** a short summary from which larger vectors are rebuilt.
* **KV cache:** the stored keys and values of earlier words.
