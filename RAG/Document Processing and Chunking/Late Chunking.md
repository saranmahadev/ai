A chunk that says "**It** was founded in 1891" is useless to a search system if "it" was named two chunks earlier. **Late chunking** lets each chunk's vector be computed after the whole document has been read.

**You need:** [[Fixed-Size and Recursive Chunking]].

## The order is the difference

| Early (usual) | Late |
| --- | --- |
| cut the text, then run the model on each piece | run the model on the whole document, then cut |
| a chunk sees only itself | each token has already seen its neighbours |

![Early chunking cuts before the model reads. Late chunking reads first, then averages the token vectors of each chunk.](_figures/late.svg)

The method needs an embedding model that accepts long inputs and gives a vector for every token ([Günther and others, 2024](https://arxiv.org/abs/2409.04701)). Each chunk's vector is the average of its tokens' vectors.

## A small demonstration

Real models mix context through attention. This stand-in does something much cruder so that it can be read: a pronoun takes on part of the meaning of the last company named before it.

```python
import numpy as np
topic = {"Acme": [1, 0, 0], "Borealis": [0, 1, 0], "founded": [0, 0, 1], "ships": [0, 0, .3]}
chunks = ["Acme makes pumps .", "It was founded in 1891 .",
          "Borealis makes radios .", "It was founded in 1952 ."]

def vectors(words, context=None):
    out = []
    for w in words:
        v = np.array(topic.get(w, [0, 0, 0]), float)
        if w in ("Acme", "Borealis"):
            context = topic[w]
        if w == "It" and context is not None:
            v = v + context                      # the model resolves the pronoun
        out.append(v)
    return out

def pool(vs):
    v = np.mean(vs, 0)
    return v / (np.linalg.norm(v) or 1)

early = [pool(vectors(c.split())) for c in chunks]

words = " ".join(chunks).split()
all_vectors = vectors(words)                     # read the whole document once
ends = np.cumsum([len(c.split()) for c in chunks])
late = [pool(all_vectors[e - len(c.split()):e]) for c, e in zip(chunks, ends)]

query = pool([np.array(topic["Borealis"], float), np.array(topic["founded"], float)])
for name, index in (("early", early), ("late", late)):
    print(f"{name:5} scores:", [round(float(query @ v), 2) for v in index])
```

```output
early scores: [0.0, 0.71, 0.71, 0.71]
late  scores: [0.0, 0.5, 0.71, 1.0]
```

## Reading the scores

The question is when Borealis was founded; the answer is the **fourth** chunk. Cut early, the two "It was founded" chunks are identical, so the search cannot choose. Cut late, the fourth stands out.

## Alternatives

* **Overlap** ([[Chunk Overlap and Size Trade-offs]]) helps only if the name is close by.
* **Add context to the text:** prefix each chunk with its title, or a sentence written by a model saying what it is about. Works with any embedding model, but costs a model call per chunk for the second.
* **Late chunking** costs one long pass and no extra text.

## Limits

* It needs a long-input model that exposes token vectors. Many hosted embedding APIs return one vector only.
* A document longer than the model's input must still be split first.
* Mixing context can blur a chunk whose content differs from the rest of its document.
* The retrieved **text** still says "It". Give the generator the title or the surrounding chunk as well.

Measure it on your own questions before switching ([[Retrieval Metrics: Precision, Recall, MRR and NDCG]]).

## Practise

<details><summary>Why does late chunking not help if the name is in a different document?</summary>
Context is mixed only within the text the model reads in one pass.
</details>

<details><summary>Your embedding API returns one vector per input. What can you do instead?</summary>
Add the document title or a short description to each chunk's text before embedding it.
</details>

## Key terms

* **Late chunking:** embedding the whole document first and splitting the token vectors afterwards.
