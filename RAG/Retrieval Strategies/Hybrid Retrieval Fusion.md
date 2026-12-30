Run sparse and dense search and **merge** the two lists. Their scores are on different scales, so merge by **rank**.

**You need:** [[Sparse Retrieval with TF-IDF and BM25]] and [[Dense Retrieval]].

## Reciprocal rank fusion

$$\text{RRF}(d) = \sum_{\text{lists}} \frac{1}{k + \text{rank}(d)}, \qquad k \approx 60$$

```python
def rrf(rankings, k=60):
    scores = {}
    for ranking in rankings:
        for rank, doc in enumerate(ranking, 1):
            scores[doc] = scores.get(doc, 0) + 1 / (k + rank)
    return sorted(((d, round(s, 4)) for d, s in scores.items()), key=lambda x: -x[1])

sparse = ["expenses", "training", "laptop"]
dense = ["parental", "leave", "expenses"]
print(rrf([sparse, dense]))
```

```output
[('expenses', 0.0323), ('parental', 0.0164), ('training', 0.0161), ('leave', 0.0161), ('laptop', 0.0159)]
```

A passage both methods rank reasonably beats one that only a single method likes. There is nothing to train, and no scores to calibrate ([Cormack and others, 2009](https://doi.org/10.1145/1571941.1572114)).

## Alternative

A weighted sum of normalised scores can do better when you have data to tune the weight, and break when score ranges shift.

## Practise

<details><summary>What does a large k do?</summary>
It flattens the differences between ranks, so appearing in several lists matters more than being first in one.
</details>

## Key terms

* **Hybrid search:** combining keyword and vector search.
