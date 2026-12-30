Ask what goes in and what must come out. That usually settles the family.

**You need:** [[Encoder-Only Architectures]], [[Decoder-Only Architectures]], [[Encoder-Decoder Architectures as a Pattern]] and [[Why Attention Replaced Recurrence]].

| Task | Natural choice |
| --- | --- |
| classify or tag text, make embeddings | encoder-only |
| continue text, chat, write code | decoder-only |
| turn one sequence into another (speech to text) | encoder-decoder, or decoder-only with the input as a prompt |

## The question behind the table

Is all the input available before any output is needed, and must the model write text or only judge it? Judging favours an encoder, writing a decoder.

## A cost difference

```python
source, output = 1000, 100
encoder_decoder = source ** 2 + output * source + output * (output + 1) // 2
decoder_only = (source + output) * (source + output + 1) // 2
print(f"attention pairs, encoder-decoder: {encoder_decoder:,}")
print(f"attention pairs, decoder-only:    {decoder_only:,}")
```

```output
attention pairs, encoder-decoder: 1,105,050
attention pairs, decoder-only:    605,550
```

The encoder looks both ways, which costs twice as much on the source, but gives every source token the full context. Counting pairs is only part of cost; tooling, available pretrained models and data usually matter more.

## Reading the pair counts

The encoder-decoder computes about 1.8 times as many pairs here, mostly because the encoder compares every source token with every other in both directions. Unless you are building from scratch, what pretrained models exist for your language and task will usually decide.

## In practice

Large general-purpose decoder models now handle tasks of all three kinds. A small encoder remains far cheaper for high-volume classification or retrieval.

## Practise

<details><summary>Which would you use to classify millions of messages a day?</summary>
A small encoder-only model, fine-tuned on labelled examples.
</details>

## Key terms

* **Task shape:** the form of the input and the required output.
