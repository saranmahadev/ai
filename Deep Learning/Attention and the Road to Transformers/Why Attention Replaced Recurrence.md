Recurrent networks pass information hand to hand, one step at a time. Self-attention connects any two positions **directly** and computes all positions **at once**.

**You need:** [[Encoder-Decoder Architectures with Attention]] and [[Vanishing and Exploding Gradients]].

![A recurrent network links neighbours in a chain; attention links every pair directly.](_figures/paths.svg)

## The telephone game

In a recurrent network a fact from the first word reaches the hundredth only after 99 rewrites of a small state, any of which may lose it. With attention the hundredth word reads the first directly.

## The comparison

| For n tokens of width d | RNN | Self-attention |
| --- | --- | --- |
| arithmetic | n d² | n² d |
| steps that must run in turn | n | 1 |
| path between distant tokens | n | 1 |
| memory during training | n d | n² |

```python
d = 512
for n in (100, 1_000, 100_000):
    print(f"{n:7} tokens:  RNN {n * d * d:.1e}   attention {n * n * d:.1e}")
```

```output
    100 tokens:  RNN 2.6e+07   attention 5.1e+06
   1000 tokens:  RNN 2.6e+08   attention 5.1e+08
 100000 tokens:  RNN 2.6e+10   attention 5.1e+12
```

Below n = d attention is even cheaper; for very long inputs its quadratic cost dominates, which drives the efficient variants in [[Transformers]] and renewed interest in recurrence-like models.

## Reading the operation counts

At 100 tokens attention is cheaper than the RNN. At 100,000 it is 200 times dearer, since n² d outgrows n d². Yet it still often runs faster on a GPU for moderate lengths, because its work happens in parallel while the RNN's must wait step by step.

## Why it won

* Graphics processors are built for large parallel matrix products.
* Short paths make long-range links far easier to learn.
* It scaled: more data and compute kept improving results.

## What was given up

A recurrent model needs a fixed amount of memory to generate the next token. A Transformer must keep the keys and values of all earlier tokens, and that cache grows with the text.

## Practise

<details><summary>Why can training process all positions in parallel while generation cannot?</summary>
In training the whole text is known; in generation each token depends on the one just produced.
</details>

## Key terms

* **Sequential depth:** the number of operations that must happen one after another.
