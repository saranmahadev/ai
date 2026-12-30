**Dense** retrieval compares learned vectors, so a question can match a passage that uses **different words**.

**You need:** [[Sparse Retrieval with TF-IDF and BM25]] and [[Bi-Encoders and Dense Embeddings]].

## Where each wins

| Question | Sparse | Dense |
| --- | --- | --- |
| "holiday allowance" (the text says "paid leave") | misses | finds |
| "error E-4471" | finds | may return a similar-looking code |
| "can I work from Spain" | weak | strong |
| a rare product name | strong | weak if unseen in training |

## How meaning becomes geometry

The encoder places texts used in similar ways near each other, so "holiday allowance" lands close to "paid leave" without sharing a word. The search is then only a question of which stored points are nearest. Everything clever happens in the training of the encoder.

## A toy dense retriever

Concept vectors stand in for a trained encoder, to show the mechanism:

```python
import numpy as np
concepts = {"holiday": [1, 0, 0], "vacation": [1, 0, 0], "leave": [1, 0, 0], "allowance": [.6, .4, 0],
            "paid": [.5, .5, 0], "laptop": [0, 0, 1], "stolen": [0, 0, 1], "lost": [0, 0, 1],
            "meals": [0, 1, 0], "receipts": [0, 1, 0]}

def embed(text):
    v = np.sum([concepts[w] for w in text.split() if w in concepts], axis=0)
    return v / np.linalg.norm(v)

passages = ["paid leave", "lost laptop", "meals receipts"]
for q in ("holiday allowance", "stolen computer"):
    print(q, {p: round(float(embed(p) @ embed(q)), 2) for p in passages})
```

```output
holiday allowance {'paid leave': 1.0, 'lost laptop': 0.0, 'meals receipts': 0.24}
stolen computer {'paid leave': 0.0, 'lost laptop': 1.0, 'meals receipts': 0.0}
```

A real model learns such directions from data ([[Bi-Encoders and Dense Embeddings]]).

## Reading the scores

"Holiday allowance" scores 1.0 against paid leave. It also scores 0.24 against meal receipts, because "allowance" leans towards money in this toy. Nothing is exactly zero in real models: unrelated passages still get positive scores, often not far below related ones. So a threshold must be set from examples of good and bad matches for **your** model, and re-set when the model changes.

## Cautions

A dense search **always** returns its k nearest, even when nothing is relevant; set a score threshold or let the generator say it found nothing. And similarity is not truth: "leave **is** allowed" and "leave is **not** allowed" can be very close.

## Practise

<details><summary>Why use both?</summary>
Their mistakes differ, so combining them recovers more ([[Hybrid Retrieval Fusion]]).
</details>

## Key terms

* **Dense vector:** a short vector with all entries used.
