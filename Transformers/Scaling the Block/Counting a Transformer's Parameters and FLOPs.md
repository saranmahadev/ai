A model's size and cost follow from a few shapes. Counting them by hand lets you check any published number.

**You need:** [[Assembling One Transformer Block]], [[Weight Tying]] and [[The Feed-Forward Sublayer]].

## Where the numbers come from

Each layer has four 768 × 768 attention matrices (about 2.36 million), two feed-forward matrices of 768 × 3,072 (about 4.72 million), plus biases and normalisation. That gives 7.09 million per layer, two thirds of it in the feed-forward part.

## BERT-base, completely

Width 768, 12 layers, 12 heads, feed-forward 3,072, vocabulary 30,522, 512 positions:

```python
d, ff, layers, vocab, positions = 768, 3072, 12, 30522, 512

embeddings = (vocab + positions + 2) * d + 2 * d            # tokens, positions, segments, one LayerNorm
attention = 4 * (d * d + d)                                 # Q, K, V and output, with biases
feed = (d * ff + ff) + (ff * d + d)
layer = attention + feed + 2 * (2 * d)                      # two LayerNorms
pooler = d * d + d

total = embeddings + layers * layer + pooler
print(f"embeddings {embeddings:12,}")
print(f"per layer  {layer:12,}")
print(f"pooler     {pooler:12,}")
print(f"total      {total:12,}")
```

```output
embeddings   23,837,184
per layer     7,087,872
pooler          590,592
total       109,482,240
```

About 110 million, the published figure.

```bench
id: param-counter
title: Shape to size
fallback: Change width, layers and vocabulary and see the parameter count.
```

## Work per token

A matrix multiply costs about 2 floating-point operations per parameter. So:

* **inference:** about 2 × parameters per generated token (with a KV cache), plus attention over the context;
* **training:** about 6 × parameters per token (forward plus backward).

```python
def training_flops(parameters, tokens):
    return 6 * parameters * tokens

gpt3 = training_flops(175e9, 300e9)
print(f"GPT-3's scale: about {gpt3:.1e} operations")
print(f"at 1e15 operations per second (one petaflop): {gpt3 / 1e15 / 86400 / 365:.0f} years")
```

```output
GPT-3's scale: about 3.2e+23 operations
at 1e15 operations per second (one petaflop): 10 years
```

## Reading the estimates

2 × 175 billion operations per token, 6 × for training, times the number of training tokens, gives about 3.2e+23: ten years on one petaflop machine, or days on thousands of accelerators. These counts ignore how fully hardware is used, which in practice is well below its peak.

## Memory

```python
for bits, name in ((32, "float32"), (16, "float16"), (4, "4-bit")):
    print(f"7 billion parameters in {name:8}: {7e9 * bits / 8 / 1e9:5.1f} GB")
```

```output
7 billion parameters in float32 :  28.0 GB
7 billion parameters in float16 :  14.0 GB
7 billion parameters in 4-bit   :   3.5 GB
```

Training needs several times more: gradients, optimiser state and activations.

## Practise

<details><summary>Which grows parameters faster, doubling the width or doubling the depth?</summary>
Width: the matrices grow with its square. Depth grows the count in proportion.
</details>

## Key terms

* **FLOP:** one floating-point operation.
