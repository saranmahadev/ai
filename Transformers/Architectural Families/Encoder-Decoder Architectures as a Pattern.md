Use two stacks: an **encoder** reads the source freely, and a **decoder** writes the output one token at a time while looking back at the encoder's vectors.

**You need:** [[Encoder-Only Architectures]] and [[Decoder-Only Architectures]].

![Queries come from the decoder; keys and values come from the encoder's output.](_figures/cross.svg)

## Two different kinds of looking

The decoder looks **back** at what it has written, causally, and **across** at the source, freely. The first keeps the output fluent; the second keeps it faithful to the input.

## Cross-attention

Queries come from the decoder, keys and values from the encoder:

```python
import numpy as np
rng = np.random.default_rng(0)
d = 8
source = rng.normal(size=(5, d))          # encoder output: 5 source tokens
target = rng.normal(size=(3, d))          # decoder states: 3 output tokens so far

scores = target @ source.T / np.sqrt(d)
weights = np.exp(scores) / np.exp(scores).sum(1, keepdims=True)
context = weights @ source
print("attention weights:", weights.shape, " result:", context.shape)
```

```output
attention weights: (3, 5)  result: (3, 8)
```

The table has one row per output token and one column per source token: the two lengths are independent. No causal mask is needed here, since the whole source is known.

```bench
id: cross-attention-demo
title: Looking across
fallback: Choose an output token and see which source tokens it attends to.
```

## Reading the shape

Three output tokens and five source tokens give a 3 × 5 table: each row says where one output token looked. In translation these weights often, though not reliably, line up words with their translations.

## Where it is used

Translation and summarising (T5, [Raffel and others, 2019](https://arxiv.org/abs/1910.10683)), speech recognition, and text-conditioned image generators, which attend to a text encoder's output.

## Practise

<details><summary>Which parts can be computed once and reused during generation?</summary>
The encoder's output and therefore the cross-attention keys and values.
</details>

## Key terms

* **Cross-attention:** attention from one sequence to another.
