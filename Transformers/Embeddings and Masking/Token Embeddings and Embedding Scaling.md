A token id is only a number on a list. The **embedding table** gives each id a vector, learned with the rest of the model.

**You need:** [[Byte Pair Encoding]] and [[Vector Operations]].

## Why vectors

The id 512 is not "bigger" than id 3 in any useful sense. A vector can place a token near others used like it, along hundreds of directions at once, and can be adjusted by gradient descent.

## A lookup

A table with one row per vocabulary entry. Looking up a sequence of ids gives a matrix of shape (length, width):

```python
import numpy as np
rng = np.random.default_rng(0)
vocabulary, width = 1000, 512
table = rng.normal(0, width ** -0.5, (vocabulary, width))      # small initial values
ids = np.array([[5, 17, 17, 3]])                                # a batch of one sequence
x = table[ids]
print("ids", ids.shape, "→ vectors", x.shape)
print("same id, same vector:", np.array_equal(x[0, 1], x[0, 2]))
```

```output
ids (1, 4) → vectors (1, 4, 512)
same id, same vector: True
```

## Why scale by √d

With rows initialised this small, their entries are tiny beside the position signal added next. The original Transformer multiplies embeddings by √d:

```python
position = np.sin(np.arange(width) / 10000 ** (np.arange(width) / width))
print(f"typical size of an embedding entry: {np.abs(x).mean():.3f}")
print(f"after scaling by √d:                {np.abs(x * np.sqrt(width)).mean():.3f}")
print(f"typical size of a position entry:   {np.abs(position).mean():.3f}")
```

```output
typical size of an embedding entry: 0.035
after scaling by √d:                0.798
typical size of a position entry:   0.547
```

Whether a model needs this depends on its initialisation and on how position is supplied; many current models do not add positions to embeddings at all ([[Relative Position and RoPE]]).

## Reading the sizes

An embedding entry of 0.035 next to a position entry of 0.547 means the sum is mostly position, and the word's identity is faint. Multiplying by √512, about 22.6, brings the embedding to 0.798, so that both are visible.

## What is learned

Tokens used in similar ways drift towards similar vectors ([[Word Embeddings]]). Inside a Transformer the same token's vector is then changed by context, block after block.

## Practise

<details><summary>How many parameters does a 50,000 × 768 table hold?</summary>
38.4 million.
</details>

## Key terms

* **Embedding:** a learned vector standing for a token.
