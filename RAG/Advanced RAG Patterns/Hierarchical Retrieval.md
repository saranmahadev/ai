"What did the report conclude about staffing?" has its answer in no single paragraph. **Hierarchical retrieval** builds summaries on top of the chunks and searches both, so a question can be answered at the level of detail it asks for.

**You need:** [[Re-Ranking Retrieved Results]].

## Flat search and broad questions

Ordinary retrieval returns a handful of small passages. A question about a whole section then gets a few fragments of it and misses the rest.

![Chunks are grouped and summarised, and the summaries are summarised again. Search looks at every level.](_figures/tree.svg)

[RAPTOR](https://arxiv.org/abs/2401.18059) builds the tree automatically: embed the chunks, cluster similar ones, have a model summarise each cluster, and repeat on the summaries. Documents with headings give you a tree for free.

## Two ways to use the tree

* **Collapsed:** put every node, summaries and chunks, in one index and take the best.
* **Top-down:** choose the best summary, then search only its children.

## See the difference

The "summaries" here are written by hand, standing in for a model's. Scoring counts shared words.

```python
chunks = {
    "c1": "two nurses left the ward in march",
    "c2": "night shifts were covered by agency staff",
    "c3": "the roof over ward B leaked twice",
    "c4": "repairs to the boiler are overdue",
}
summaries = {
    "s-staff": ("staffing summary: the ward is short of permanent nurses and relies on agency staff", ["c1", "c2"]),
    "s-build": ("building summary: the roof and boiler both need repairs", ["c3", "c4"]),
}

def words(text):
    return set(text.lower().replace(":", "").split()) - {"the", "a", "of", "is", "and", "on", "in", "to", "were", "by", "are"}

def best(query, texts, k):
    scored = sorted(texts, key=lambda n: -len(words(query) & words(texts[n])))
    return scored[:k]

everything = dict(chunks, **{k: v[0] for k, v in summaries.items()})
for query in ("is the ward short of staff", "how often did the roof leak"):
    print(query)
    print("  chunks only:", best(query, chunks, 2))
    print("  whole tree: ", best(query, everything, 2))
    top = best(query, {k: v[0] for k, v in summaries.items()}, 1)[0]
    print("  top-down:   ", top, "->", best(query, {c: chunks[c] for c in summaries[top][1]}, 1))
```

```output
is the ward short of staff
  chunks only: ['c1', 'c2']
  whole tree:  ['s-staff', 'c1']
  top-down:    s-staff -> ['c1']
how often did the roof leak
  chunks only: ['c3', 'c1']
  whole tree:  ['c3', 's-build']
  top-down:    s-build -> ['c3']
```

## Reading the results

The broad question finds the staffing **summary**, which states the answer; the chunks alone only give pieces to infer it from. The detailed question is still best served by a chunk. Searching every level lets the query choose.

## Choosing

| Your questions | Use |
| --- | --- |
| specific facts | flat chunks |
| themes across a document | hierarchical |
| links between named things | [[Graph-Based RAG]] |
| several dependent steps | [[Multi-Hop and Iterative Retrieval]] |

## Costs and risks

* Building the tree takes a model call per cluster.
* **Changing a document** means rebuilding the summaries above it.
* A summary can be wrong or drop the exception that mattered. Keep the links to the source chunks, and cite those.
* Top-down search fails for good if it picks the wrong branch. Collapsed search avoids that.

## Practise

<details><summary>Why cite source chunks and not the summary?</summary>
The summary was written by a model and may be wrong. The chunk is what the document actually says.
</details>

<details><summary>One paragraph changes. What must be rebuilt?</summary>
Its embedding and every summary on the path above it.
</details>
