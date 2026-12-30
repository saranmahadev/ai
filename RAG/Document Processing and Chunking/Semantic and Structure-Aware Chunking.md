Better boundaries come from the document itself: its **headings**, or the places where the **topic changes**.

**You need:** [[Fixed-Size and Recursive Chunking]] and [[Embeddings and Similarity Search]].

## Let the author do the work

Whoever wrote the document already grouped related sentences under headings. Using those boundaries costs nothing and keeps each chunk on one subject. Cutting by meaning is for text without useful structure, such as transcripts or long unbroken prose.

## By structure

Cut at headings and keep the heading **path** with each chunk:

```python
doc = """# Leave
## Annual leave
24 days a year; 5 carry over.
## Parental leave
26 weeks, paid.
# Travel
## Meals
Up to 1500 rupees a day."""

path, chunks = [], []
for line in doc.split("\n"):
    if line.startswith("#"):
        level = len(line) - len(line.lstrip("#"))
        path = path[:level - 1] + [line.lstrip("# ")]
    else:
        chunks.append(f"{' > '.join(path)}: {line}")
print("\n".join(chunks))
```

```output
Leave > Annual leave: 24 days a year; 5 carry over.
Leave > Parental leave: 26 weeks, paid.
Travel > Meals: Up to 1500 rupees a day.
```

"26 weeks, paid." alone is useless; with its path it can be found.

## By meaning

Embed each sentence and cut where neighbours stop resembling each other:

```python
from sklearn.feature_extraction.text import TfidfVectorizer
sentences = ["Leave is 24 days a year.", "Unused leave carries over to next year.",
             "Every laptop must be encrypted.", "Report a lost laptop within a day."]
v = TfidfVectorizer(stop_words="english").fit_transform(sentences)
for i in range(len(sentences) - 1):
    print(f"sentences {i + 1}-{i + 2}: similarity {(v[i] @ v[i + 1].T).toarray()[0, 0]:.2f}")
```

```output
sentences 1-2: similarity 0.38
sentences 2-3: similarity 0.00
sentences 3-4: similarity 0.26
```

The drop to zero marks the topic change. Word overlap is used here; real systems use embedding models.

```bench
id: semantic-chunk-boundary
title: Where does the topic change
fallback: Move the similarity threshold and see where chunks are cut.
```

## Choosing the threshold

Neighbouring sentences scored 0.38, 0.00 and 0.26. A threshold of 0.1 cuts once, between leave and laptops. Raise it to 0.3 and the last pair is split too. There is no universal value: it depends on the embedding model and the text, so choose it by reading the chunks it produces. Also cap the chunk size, or a long document on one topic becomes a single huge chunk.

## Is it worth it?

Structure-aware chunking is cheap and usually helps. Embedding-based cutting costs more and does not always beat good recursive splitting; test on your questions.

## Practise

<details><summary>What should a chunk from deep inside a manual carry with it?</summary>
Its document title and heading path.
</details>

## Key terms

* **Heading path:** the chain of headings above a passage.
