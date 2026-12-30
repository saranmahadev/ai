An **embedding** represents a word, image or user as a vector, learned so that related things lie close. "Find similar things" becomes geometry.

**You need:** [[Scalars and Vectors]], [[Vector Operations]], [[Cosine Similarity]] and [[Geometry in Many Dimensions]].

## A matrix of vectors

Store N items as the rows of E, each normalised to length 1. Then the cosine similarities with a query q are a single product, Eq.

```python
import numpy as np
words = ["man", "woman", "king", "queen", "apple", "banana"]
E = np.array([[0.1, 0.9, 0.0], [0.1, -0.9, 0.0], [0.9, 0.8, 0.0], [0.9, -0.8, 0.0], [0.0, 0.1, 0.9], [0.0, -0.1, 0.9]])
U = E / np.linalg.norm(E, axis=1, keepdims=True)

def nearest(vector, k=3, skip=()):
    scores = U @ (vector / np.linalg.norm(vector))
    order = [i for i in np.argsort(-scores) if words[i] not in skip]
    return [(words[i], round(float(scores[i]), 3)) for i in order[:k]]

print(nearest(E[words.index("king")], skip=("king",)))
```

```output
[('man', 0.743), ('queen', 0.117), ('apple', 0.073)]
```

These coordinates are invented for illustration. Real ones have hundreds of dimensions and are learned.

## A map of meanings

Imagine placing words on a map so that words used alike are neighbours. Finding similar words is then looking nearby. Real maps have hundreds of directions instead of two.

## Analogies

```python
v = E[words.index("king")] - E[words.index("man")] + E[words.index("woman")]
print(nearest(v, skip=("king", "man", "woman")))
```

```output
[('queen', 0.994), ('banana', 0.082), ('apple', -0.082)]
```

Word vectors trained on large texts showed this effect (Mikolov and others, [2013](https://arxiv.org/abs/1301.3781)). It is approximate, and depends on leaving out the query words.

## Cosine or distance?

Cosine ignores length; distance does not. For unit vectors they rank identically, since ‖a − b‖² = 2 − 2 cos.

```python
a, b = U[2], U[3]
print(round(float(np.sum((a - b) ** 2)), 4), round(float(2 - 2 * a @ b), 4))
```

```output
1.7655 1.7655
```

## Cost and shortcuts

Exact search costs N·d multiplications per query. Large systems use **approximate** indexes that look at a small part of the data ([[RAG]]).

## Cautions

Vectors from different models cannot be compared. Embeddings absorb the biases of their training text.

## Practise

<details><summary>Multiplications for 10⁶ vectors of length 768?</summary>
About 7.7 × 10⁸.
</details>

## Key terms

* **Embedding:** a learned vector for an item.
* **Nearest neighbour:** the most similar stored item.
