"**Attention Is All You Need**" ([Vaswani and others, 2017](https://arxiv.org/abs/1706.03762)) introduced the Transformer for machine translation. This walks through the whole design.

**You need:** [[Assembling One Transformer Block]], [[Positional Encoding]] and [[Encoder-Decoder Architectures with Attention]].

![An encoder stack reads the source sentence; a decoder stack produces the translation and attends to the encoder's output.](_figures/transformer.svg)

## The problem it addressed

Recurrent translators processed words one after another, which is slow to train and strains long-range links ([[Why Attention Replaced Recurrence]]). The paper removed recurrence and convolution altogether.

## How a translation flows

The encoder reads the whole source sentence once, every word attending to every other. The decoder writes the target one word at a time: it looks back at what it has written, then looks across at the encoder's output to decide what to say next.

## The architecture

* **Encoder:** 6 layers, each self-attention then feed-forward.
* **Decoder:** 6 layers, each **masked** self-attention, **cross-attention** to the encoder, then feed-forward.
* Width 512, 8 heads of 64, feed-forward width 2048.
* Residual connection and LayerNorm around each sublayer (post-norm).
* Sinusoidal positions added to embeddings scaled by √512.
* One table shared by both embeddings and the output layer.

Count its parameters (a shared vocabulary of about 37,000):

```python
d, ff, V = 512, 2048, 37_000
attention = 4 * (d * d + d)
feed = d * ff + ff + ff * d + d
norm = 2 * d
encoder = 6 * (attention + feed + 2 * norm)
decoder = 6 * (2 * attention + feed + 3 * norm)
embedding = V * d
print(f"encoder {encoder / 1e6:.1f}M, decoder {decoder / 1e6:.1f}M, embeddings {embedding / 1e6:.1f}M")
print(f"total about {(encoder + decoder + embedding) / 1e6:.0f}M")
```

```output
encoder 18.9M, decoder 25.2M, embeddings 18.9M
total about 63M
```

## Training

Adam (β₂ = 0.98), dropout 0.1, label smoothing 0.1, and this schedule with 4,000 warm-up steps:

```python
def rate(step, d=512, warmup=4000):
    return d ** -0.5 * min(step ** -0.5, step * warmup ** -1.5)

for step in (100, 1000, 4000, 16000, 100000):
    print(f"step {step:6}: {rate(step):.2e}")
```

```output
step    100: 1.75e-05
step   1000: 1.75e-04
step   4000: 6.99e-04
step  16000: 3.49e-04
step 100000: 1.40e-04
```

## Results

On WMT 2014 the large model reached BLEU 28.4 for English→German and 41.8 for English→French, ahead of the best previous systems, at lower training cost: 3.5 days on eight GPUs.

## Reading the schedule

The rate rises for 4,000 steps from near zero to 6.99e-04 and then falls with the square root of the step. The warm-up protects the post-norm network while its weights are still random; the decay lets it settle.

## What has changed since

| Then | Common now |
| --- | --- |
| encoder and decoder | decoder-only for language models ([[Architectural Families]]) |
| post-norm, LayerNorm | pre-norm, often RMSNorm |
| ReLU feed-forward | GELU or gated |
| sinusoidal positions | rotary ([[Relative Position and RoPE]]) |
| full attention | caching, grouped-query and faster kernels |

The core, attention plus feed-forward with residuals, is unchanged.

## Practise

<details><summary>Which attention in the decoder takes its keys and values from the encoder?</summary>
Cross-attention.
</details>

## Key terms

* **Cross-attention:** queries from one sequence, keys and values from another.
