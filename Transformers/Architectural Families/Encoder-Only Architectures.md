An **encoder** lets every token attend to every other, in both directions. It reads a whole input and produces a context-aware vector for each token. BERT is the standard example.

**You need:** [[Attention Masks: Padding and Causal Masking]] and [[Assembling One Transformer Block]].

## Why both directions help

"The bank of the river" and "the bank raised rates" are only told apart by what follows "bank". An encoder's vector for that word can use the whole sentence, which suits tasks where all the text is available at once.

## The training objective

With no causal mask, predicting the next token would be trivial: the answer is visible. So hide some tokens and ask for them back (**masked language modelling**):

```python
import numpy as np
rng = np.random.default_rng(3)
words = "the cat sat on the mat because it was warm".split()

inputs, targets = list(words), ["·"] * len(words)
for i in rng.choice(len(words), 2, replace=False):
    targets[i] = words[i]                 # the loss is computed only here
    inputs[i] = "[MASK]"
print("input: ", " ".join(inputs))
print("target:", " ".join(targets))
```

```output
input:  [MASK] cat sat on the mat because [MASK] was warm
target: the · · · · · · it · ·
```

The model may use words on **both** sides of each gap. BERT masks 15% of tokens ([Devlin and others, 2018](https://arxiv.org/abs/1810.04805)).

## Reading the masked example

The model must fill both gaps from context: the words after the first gap help as much as those before it. Only masked positions are scored, so each sentence gives a few training signals, while a causal model gets one at every position.

## Using the vectors

* **Classify the whole input:** one extra token's vector (or an average) goes to a small output layer.
* **Label each token:** names, parts of speech.
* **Embed text** for search ([[RAG]]).

An encoder does not generate fluent text: it was never trained to continue one.

## Practise

<details><summary>Why is BERT suited to classification?</summary>
Each token's vector already reflects the whole sentence, on both sides.
</details>

## Key terms

* **Masked language modelling:** predicting hidden tokens from the rest.
