Attention ignores order. The simplest remedy: give **every position its own learned vector** and add it to the token's vector.

**You need:** [[Token Embeddings and Embedding Scaling]].

## Why anything is needed

```python
import numpy as np
rng = np.random.default_rng(0)
x = rng.normal(size=(3, 4))                       # three tokens, no position information

def attend(v):
    s = v @ v.T
    a = np.exp(s) / np.exp(s).sum(1, keepdims=True)
    return a @ v

order = [2, 0, 1]
print("shuffling the input only shuffles the output:", np.allclose(attend(x)[order], attend(x[order])))
position = rng.normal(size=(3, 4))
print("same once positions are added:", np.allclose(attend(x + position)[order], attend(x[order] + position)))
```

```output
shuffling the input only shuffles the output: True
same once positions are added: False
```

Without positions, "dog bites man" and "man bites dog" give each word the same result.

## Why addition works at all

Token and position are added into one vector, which sounds like mixing them beyond recovery. With hundreds of dimensions there is room for the two to occupy largely separate directions, and training arranges that.

## A second table

```python
table = rng.normal(0, 0.02, (512, 768))           # one row per position
print(f"{table.size:,} parameters for 512 positions of width 768")
```

```output
393,216 parameters for 512 positions of width 768
```

```bench
id: learned-pos-embed
title: Positions as vectors
fallback: Pick positions and compare their vectors.
```

BERT and GPT-2 use learned positions.

## Reading the two checks

Without positions, shuffling the words only shuffles the outputs, so the model literally cannot tell the order. Adding a position vector breaks the symmetry. The table costs 393,216 numbers here, small beside the rest of the model; the real cost is the hard limit on length.

## The limit

There is **no row** for a position beyond the table, so the model cannot accept longer inputs without new, untrained rows. Positions seen rarely in training are also learned poorly. [[Relative Position and RoPE]] addresses this.

## Practise

<details><summary>Are learned embeddings better than sinusoidal ones?</summary>
The original paper found nearly identical results at the lengths it trained on.
</details>

## Key terms

* **Position embedding:** a vector standing for a place in the sequence.
