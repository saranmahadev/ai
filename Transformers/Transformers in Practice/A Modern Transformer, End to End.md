The original Transformer and a current language model share a shape, but nearly every part has been replaced. This lesson follows one request through a modern decoder-only model, using **Llama 3 8B** as the worked example.

**You need:** [[Capstone: Assembling a Tiny Transformer from the Ground Up]].

*Last reviewed January 2027.*

## What changed, and why

| Part | Original (2017) | Typical now | Reason |
| --- | --- | --- | --- |
| normalisation | LayerNorm after each sublayer | **RMSNorm before** | stabler deep training, cheaper |
| positions | added sinusoids | **RoPE**, rotating queries and keys | relative distance, extends better |
| attention heads | own keys and values per head | **grouped**: heads share them | much smaller cache |
| feed-forward | two layers with ReLU | **gated (SwiGLU)** | better quality per parameter |
| structure | encoder and decoder | **decoder only** | one stack for generation |

Each has its own lesson: [[RMSNorm vs LayerNorm]], [[Relative Position and RoPE]], [[Multi-Query and Grouped-Query Attention]], [[Modern Feed-Forward Variants: SwiGLU and GeGLU]] and [[Decoder-Only Architectures]]. Large models may also use [[Mixture-of-Experts Transformer Blocks]]; this one does not. Newer designs go further in saving memory, with [[Multi-Head Latent Attention]], [[Hybrid Attention]] or [[Looped Transformers]]. The path below stays the same.

## The path of one token

1. **Tokenise** the text into ids.
2. **Embed:** look up a vector of 4,096 numbers.
3. **32 blocks,** each: normalise → self-attention → add; normalise → gated feed-forward → add.
4. **Final normalisation,** then a linear layer giving a score for each of 128,256 tokens.
5. **Sample** one token and repeat from step 2 for the new one.

![One block: the input goes around both the attention and the feed-forward sublayers and is added back.](_figures/modern-block.svg)

## Count the parameters yourself

The published configuration is enough to reconstruct the model's size.

```python
d, layers, heads, kv_heads, ffn, vocab = 4096, 32, 32, 8, 14336, 128256
head = d // heads

attention = d * d + 2 * d * (kv_heads * head) + d * d     # queries, keys and values, output
feed_forward = 3 * d * ffn                                # gate, up and down
norms = 2 * d
block = attention + feed_forward + norms
total = vocab * d + layers * block + d + vocab * d        # embeddings, blocks, final norm, output

for name, n in (("attention", attention), ("feed-forward", feed_forward), ("one block", block)):
    print(f"{name:13} {n:>13,}")
print(f"{'whole model':13} {total:>13,}")
print(f"feed-forward share of a block: {feed_forward / block:.0%}")
```

```output
attention        41,943,040
feed-forward    176,160,768
one block       218,112,000
whole model   8,030,261,248
feed-forward share of a block: 81%
```

About **8.03 billion**, which is where "8B" comes from ([Llama 3 paper](https://arxiv.org/abs/2407.21783)).

## Why grouped heads matter

While generating, the model keeps the keys and values of every earlier token ([[KV-Caching for Autoregressive Inference]]).

```python
def cache_gb(kv, tokens, bytes_each=2):                   # 2 bytes: 16-bit numbers
    return 2 * layers * kv * head * tokens * bytes_each / 1e9

weights_gb = total * 2 / 1e9
print(f"weights: {weights_gb:.1f} GB")
for tokens in (8_192, 131_072):
    print(f"{tokens:>7} tokens: cache {cache_gb(8, tokens):5.1f} GB with 8 groups, {cache_gb(32, tokens):5.1f} GB with 32 heads")
```

```output
weights: 16.1 GB
   8192 tokens: cache   1.1 GB with 8 groups,   4.3 GB with 32 heads
 131072 tokens: cache  17.2 GB with 8 groups,  68.7 GB with 32 heads
```

## Reading the numbers

* The **feed-forward layers hold most of the parameters**, not attention.
* At long context the cache for **one** conversation approaches the size of the whole model. Sharing keys and values across four heads cuts it to a quarter.
* Every user needs their own cache, so memory limits how many can be served at once ([[Inference Serving Trade-offs]]).

## From a base model to what you use

The architecture only predicts the next token. Behaviour comes from training: pretraining, then instruction tuning and preference optimisation, covered in the LLMs course.

## Choosing what to change

For a long-context application, look first at the cache: fewer key-value heads, [[Sparse and Local (Windowed) Attention]], or [[IO-Aware Attention Computation]] for speed. For cheaper serving, quantise the weights. Changing the architecture means training again; the other two do not.

## Practise

<details><summary>Why does the cache not depend on the number of query heads here?</summary>
Only keys and values of past tokens are stored. Queries belong to the current token and are discarded.
</details>

<details><summary>Doubling the context length does what to the cache, and to the weights?</summary>
It doubles the cache and leaves the weights unchanged.
</details>
