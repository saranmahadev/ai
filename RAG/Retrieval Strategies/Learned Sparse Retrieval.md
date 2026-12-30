Keyword search misses a document that says "automobile" when you typed "car". **Learned sparse retrieval** keeps the speed and readability of keyword search, but lets a model decide which words a text should be indexed under, including words it never uses.

**You need:** [[Sparse Retrieval with TF-IDF and BM25]] and [[Dense Retrieval]].

## Three ways to index a text

| Method | What is stored | Misses synonyms? | Can you read it? |
| --- | --- | --- | --- |
| BM25 | its own words, weighted by counts | yes | yes |
| Dense | one short list of numbers | no | no |
| Learned sparse | a few hundred weighted words, some added | much less | yes |

[SPLADE](https://arxiv.org/abs/2107.05720) is the best-known example. A language model reads the text and gives a weight to words of its vocabulary; a training penalty keeps most weights at zero, so the result still fits an ordinary inverted index.

## What expansion does

In SPLADE the weights are learned from questions and their relevant passages. Here they are **written by hand** to show the mechanics; only the scoring is real.

```python
documents = {
    "A": "the automobile would not start in the cold",
    "B": "start your car insurance claim online",
    "C": "cold weather recipes for a warm start",
}
# what a trained model might add, with its weights
expansion = {"automobile": {"car": 0.9, "vehicle": 0.7}, "car": {"automobile": 0.8, "vehicle": 0.6},
             "cold": {"winter": 0.6}, "start": {"ignition": 0.4}}
stop = {"the", "a", "in", "would", "not", "your", "for"}

def index(text, expand):
    weights = {}
    for word in text.split():
        if word in stop:
            continue
        weights[word] = 1.0
        for extra, w in (expansion.get(word, {}) if expand else {}).items():
            weights[extra] = max(weights.get(extra, 0), w)
    return weights

query = {"car": 1.0, "winter": 1.0, "ignition": 1.0}
for expand in (False, True):
    scores = {name: sum(query[t] * w for t, w in index(text, expand).items() if t in query)
              for name, text in documents.items()}
    print("expanded" if expand else "plain   ", {k: round(v, 2) for k, v in scores.items()})
```

```output
plain    {'A': 0, 'B': 1.0, 'C': 0}
expanded {'A': 1.9, 'B': 1.4, 'C': 1.0}
```

## Reading the scores

The query is about a car not starting in winter. With plain words only B matches, on "car", although it is about insurance. After expansion A, which shares **no word** with the query, ranks first.

You can also see **why** it matched: the shared terms are car, winter and ignition. A dense score cannot be taken apart this way.

## Choosing

* **BM25:** no model, no training, excellent for exact names and codes. Start here.
* **Learned sparse:** when vocabulary mismatch hurts and you need inverted-index speed and explainable matches.
* **Dense:** when meaning matters more than wording.
* **Hybrid** ([[Hybrid Retrieval Fusion]]) is often better than any one.

## Limits

* Indexing needs a model pass over every document, and again when the model changes.
* Expansion makes the index larger and queries slower than BM25.
* The model may add unsuitable words in a specialist domain it was not trained on.

## Practise

<details><summary>A search for the part number "XK-42b" fails with dense retrieval. Which method would you try?</summary>
BM25 or another word-based index, which matches exact strings.
</details>

<details><summary>What keeps a learned sparse representation sparse?</summary>
A training penalty on the number and size of non-zero weights.
</details>

## Key terms

* **Term expansion:** indexing a text under related words it does not contain.
