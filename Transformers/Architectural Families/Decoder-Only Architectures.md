A **decoder-only** model hides the future from every token and learns to predict the next one. This is the design of GPT and most current language models.

**You need:** [[Encoder-Only Architectures]].

## The training objective

```python
words = "the cat sat on the mat".split()
for i in range(1, len(words)):
    print(f"{' '.join(words[:i]):22} → {words[i]}")
```

```output
the                    → cat
the cat                → sat
the cat sat            → on
the cat sat on         → the
the cat sat on the     → mat
```

Every position is a training example, and no labels are needed. Compare the encoder: it learns from the few masked positions, using both sides; the decoder learns from all positions, using the left side only.

## Why the loss and the use match

The model is trained to do exactly what it will do when used: continue text from what is on the left. Nothing needs to change between training and generating, unlike an encoder, which was never asked to produce a sentence word by word.

## Generating

Predict, pick a token, append it, repeat:

```bench
id: decoder-generate
title: One token at a time
fallback: Step through generation and watch each new token join the input.
```

## Reading the training pairs

One five-word sentence gives five training examples, from "the → cat" to "the cat sat on the → mat". The same sentence is computed once, with the causal mask keeping each prediction honest.

## Why this family took over language

Almost any task can be written as text to be continued: a question followed by its answer, a sentence followed by its translation. One model, one interface. See [[Building and Training a Small GPT]] and [[LLMs]].

Source: Radford and others, *Improving language understanding by generative pre-training* (2018).

## Practise

<details><summary>Why can a decoder not use later words to understand an earlier one?</summary>
The causal mask hides them; only later positions can combine both.
</details>

## Key terms

* **Autoregressive:** producing output one step at a time, each conditioned on the earlier ones.
