A model can know something in two ways: stored in its **weights**, or **looked up** at the moment of answering.

**You need:** [[Embeddings and Similarity Search]].

![Parametric knowledge sits inside the model's weights; non-parametric knowledge sits in documents the model reads at answer time.](_figures/two.svg)

## The difference

```python
import numpy as np
# parametric: fit a line, then throw the data away; only two numbers remain
x = np.array([1.0, 2, 3, 4, 5]); y = np.array([3.1, 4.9, 7.2, 8.8, 11.0])
slope, intercept = np.polyfit(x, y, 1)
print(f"weights: slope {slope:.2f}, intercept {intercept:.2f}")

# non-parametric: keep the examples and look up the nearest
table = dict(zip(x, y))
query = 3.2
nearest = min(table, key=lambda k: abs(k - query))
print(f"at {query}: model says {slope * query + intercept:.2f}, lookup says {table[nearest]} (from x = {nearest:.0f})")

table[6.0] = 40.0                      # new fact: just add it
print(f"after adding a fact, lookup at 6 says {table[6.0]}; the fitted line still says {slope * 6 + intercept:.2f}")
```

```output
weights: slope 1.97, intercept 1.09
at 3.2: model says 7.39, lookup says 7.2 (from x = 3)
after adding a fact, lookup at 6 says 40.0; the fitted line still says 12.91
```

## What follows from it

| | Parametric (weights) | Non-parametric (documents) |
| --- | --- | --- |
| Update | retrain | edit a file |
| Point to a source | hard | natural |
| Remove one fact | very hard | delete it |
| Works without a search step | yes | no |
| Generalises | well | only as far as what is found |

**RAG** (retrieval-augmented generation) combines them: the weights supply language and reasoning, the documents supply facts ([Lewis and others, 2020](https://arxiv.org/abs/2005.11401)).

## Practise

<details><summary>A customer asks to be forgotten. Which kind of storage makes that easy?</summary>
Documents: delete the records. Facts absorbed into weights are hard to remove reliably.
</details>

## Key terms

* **Non-parametric:** keeping the data and consulting it, rather than compressing it into fixed weights.
