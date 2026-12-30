Small chunks are precise but lose context. Large chunks keep context but blur the match. **Overlap** repeats a little text so a fact cut at a boundary survives.

**You need:** [[Fixed-Size and Recursive Chunking]].

## Measure it

Cut a text at several sizes and count how often a two-part fact ends up whole in some chunk:

```python
import random
random.seed(0)

def survives(size, overlap, fact_length=40, trials=20_000, doc_length=10_000):
    step = size - overlap
    hits = 0
    for _ in range(trials):
        start = random.randrange(doc_length - fact_length)
        chunk_start = (start // step) * step                 # last chunk beginning at or before the fact
        hits += start + fact_length <= chunk_start + size
    return hits / trials

print(" size overlap  fact kept whole  text stored")
for size, overlap in ((100, 0), (100, 20), (100, 50), (400, 0), (400, 50)):
    print(f"{size:5} {overlap:7}  {survives(size, overlap):15.0%}  {size / (size - overlap):10.2f}×")
```

```output
 size overlap  fact kept whole  text stored
  100       0              61%        1.00×
  100      20              76%        1.25×
  100      50             100%        2.00×
  400       0              91%        1.00×
  400      50             100%        1.14×
```

Overlap rescues facts at boundaries, at the price of storing and sometimes retrieving the same text twice. Larger chunks also cut fewer facts.

## Choosing

Start with a few hundred tokens and 10–20% overlap, then **measure** retrieval on real questions ([[Retrieval Metrics: Precision, Recall, MRR and NDCG]]). Question-and-answer pages may suit small chunks; legal clauses, large ones.

A useful trick: **search small, return big.** Index sentences, but send the model the surrounding section.

## Practise

<details><summary>Why not use 100% overlap?</summary>
The step would be zero: the same chunk for ever. Even high overlap multiplies storage for little gain.
</details>

## Key terms

* **Overlap:** text shared between neighbouring chunks.
