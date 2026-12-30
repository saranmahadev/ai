A **cross-encoder** reads the question and a passage **together** and outputs one relevance score. It is more accurate and far slower.

**You need:** [[Bi-Encoders and Dense Embeddings]].

## Why reading together helps

A bi-encoder must decide what to keep in a passage's vector **before knowing the question**. A cross-encoder reads both at once, so it can attend to exactly the part of the passage the question is about, and notice negation, direction and conditions.

## What separate vectors can lose

Squeezed into one vector each, details such as who did what can vanish. In the extreme case of averaging word vectors:

```python
from collections import Counter
q = "does the manager approve the employee"
a = "the manager approves the employee request"
b = "the employee approves the manager request"
bag = lambda s: Counter(w.rstrip("s") for w in s.split())
print("bag of words a == b:", bag(a) == bag(b))

def reads_both(question, passage):                      # a stand-in for joint reading: compare word order
    pairs = lambda s: {(x.rstrip("s"), y.rstrip("s")) for x, y in zip(s.split(), s.split()[1:])}
    return len(pairs(question) & pairs(passage))
print("joint score:", reads_both(q, a), "vs", reads_both(q, b))
```

```output
bag of words a == b: True
joint score: 4 vs 3
```

A real cross-encoder is a Transformer over "question [SEP] passage", with attention between every word of both.

## Reading the example

The two sentences contain the same words, so a bag of words cannot separate them. Comparing adjacent word pairs can: the first shares more order with the question. This stand-in is far cruder than a real cross-encoder, and real bi-encoders do keep some word order, but the direction of the weakness is the same.

## Cost forces two stages

```python
passages = 1_000_000
per_pair_ms = 5
print(f"cross-encode everything: {passages * per_pair_ms / 1000 / 60:.0f} minutes per question")
print(f"re-rank the top 100:     {100 * per_pair_ms / 1000:.1f} seconds")
```

```output
cross-encode everything: 83 minutes per question
re-rank the top 100:     0.5 seconds
```

(Illustrative timings, one passage at a time.) So a fast search proposes, and the cross-encoder **re-ranks** ([[Re-Ranking Retrieved Results]]).

```python no-run
from sentence_transformers import CrossEncoder
ranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
print(ranker.predict([("How much holiday do I get?", "24 days of paid leave."),
                      ("How much holiday do I get?", "Report lost laptops.")]))
```

## Practise

<details><summary>Can a re-ranker rescue a passage the first search missed?</summary>
No. It only reorders what it is given.
</details>

## Key terms

* **Re-ranker:** a second model that reorders candidates.
