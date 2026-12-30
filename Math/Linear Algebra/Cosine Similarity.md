**Cosine similarity** is the cosine of the angle between two vectors: the dot product divided by both lengths. It runs from −1 to 1, ignores size, and is the usual way to compare embeddings.

**You need:** [[Dot Product]], [[Norms and Distance]] and [[Sine, Cosine and the Unit Circle]].

## Direction, not size

cos θ = (a · b) / (‖a‖ ‖b‖)

| Value | Meaning |
| --- | --- |
| 1 | same direction |
| 0 | at right angles |
| −1 | opposite |

A short and a long document on one subject have very different word counts that point the same way.

```python
import numpy as np

def cosine(a, b):
    a, b = np.asarray(a), np.asarray(b)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

A, B, C = [3, 1], [6, 2], [1, 3]
print(round(cosine(A, B), 3), round(cosine(A, C), 3))
print(round(float(np.linalg.norm(np.subtract(A, B))), 3))
```

```output
1.0 0.6
3.162
```

A and B are some distance apart and still have similarity 1.

## Why ignore length

A long report and a short note on the same subject use words in similar proportions. Their vectors point the same way while differing greatly in length, and the angle is what says they match.

## Searching a collection

Scale every row to length 1 once. Then one matrix product gives all the similarities.

```python
documents = np.array([[5, 1, 0], [4, 0, 1], [0, 3, 4], [1, 4, 3]], dtype=float)
query = np.array([1, 0, 0], dtype=float)

unit = documents / np.linalg.norm(documents, axis=1, keepdims=True)
scores = unit @ (query / np.linalg.norm(query))
print(np.round(scores, 3), "best:", int(scores.argmax()))
```

```output
[0.981 0.97  0.    0.196] best: 0
```

This is the heart of vector search, which the [[RAG]] course builds on.

## Centre first, sometimes

If all vectors share a large common part, every pair looks similar. Subtracting the mean removes it. Cosine similarity of centred data is the **correlation coefficient**.

```python
x, y = np.array([101, 102, 103]), np.array([103, 102, 101])
print(round(cosine(x, y), 4), round(cosine(x - x.mean(), y - y.mean()), 4))
```

```output
0.9999 -1.0
```

Raw, the two look almost identical; centred, they are exact opposites.

## Cautions

A cosine value has no universal meaning: what counts as "close" depends on where the vectors came from. And the zero vector has no direction, so code must handle it.

## Practise

<details><summary>If b = 10a, what is the cosine similarity?</summary>
1. And if b = −10a, it is −1.
</details>

## Key terms

* **Cosine similarity:** the dot product of the two unit vectors.
* **Correlation:** cosine similarity after subtracting the means.
