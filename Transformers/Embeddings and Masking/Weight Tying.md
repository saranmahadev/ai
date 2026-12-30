At the output, the model scores every vocabulary entry against its final vector. **Weight tying** uses the input embedding table for that too.

**You need:** [[Token Embeddings and Embedding Scaling]].

![One table is used at the input to look up vectors and at the output to score every token.](_figures/tying.svg)

## Why one table can serve both

At the input the table answers "what vector stands for this token?". At the output the question is reversed: "which token does this vector stand for?". A good set of vectors for one is a reasonable set for the other.

## The two uses

```python
import numpy as np
rng = np.random.default_rng(0)
E = rng.normal(0, 0.1, (6, 4))                      # 6 tokens, width 4
x = E[[2]]                                           # input: look up a row
h = 10 * E[5] + rng.normal(0, 0.1, 4)                # suppose the network's final vector points towards token 5
logits = E @ h                                       # output: compare h with every row
print("scores per token:", np.round(logits, 3))
print("highest:", int(logits.argmax()))
```

```output
scores per token: [-0.063 -0.02  -0.124  0.052 -0.045  0.247]
highest: 5
```

The score is a dot product with each token's vector: the output asks which token's embedding the final state resembles.

## The catch

Sharing forces one set of vectors to do two jobs. It saves the most in **small** models, where the table is a large part of all parameters: about 23 million of BERT-base's 110 million or so. In a model of tens of billions, the same saving hardly matters.

## What it saves

```python
for name, v, d in (("BERT-base size", 30_522, 768), ("GPT-2 size", 50_257, 768)):
    print(f"{name:15} one table {v * d / 1e6:.1f}M parameters saved")
```

```output
BERT-base size  one table 23.4M parameters saved
GPT-2 size      one table 38.6M parameters saved
```

BERT and GPT-2 tie their weights; many large recent models keep separate tables, having parameters to spare and finding it works as well or better. Source: [Press and Wolf, 2016](https://arxiv.org/abs/1608.05859).

## Practise

<details><summary>What constraint does tying impose?</summary>
The input vectors and output vectors must be the same size and serve both roles.
</details>

## Key terms

* **Logits:** the unnormalised scores over the vocabulary.
