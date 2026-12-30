When memory is large, **search** it for what is relevant now, as [[Dense Retrieval]] searches documents.

**You need:** [[Short-Term vs. Long-Term Agent Memory]].

## Same machinery, different material

Store memories, index them, and at each step search with a query made from the current situation, then place the results in the prompt. The difference from document search is that memories have an age and an importance, they contradict each other over time, and most of them are written by the agent itself.

## Relevance is not the only signal

[Generative Agents](https://arxiv.org/abs/2304.03442) scored memories by **recency**, **importance** and **relevance** together:

```python
memories = [  # (text, age in days, importance 0-1, words)
    ("is allergic to peanuts",        200, 1.0, {"food", "allergy"}),
    ("had idli for breakfast",          1, 0.1, {"food", "breakfast"}),
    ("prefers window seats",           30, 0.4, {"travel", "seat"}),
]
def score(m, query, w=(1, 1, 1)):
    _, age, importance, words = m
    recency = 0.99 ** age
    relevance = len(words & query) / len(query)
    return w[0] * recency + w[1] * importance + w[2] * relevance

query = {"food", "dinner"}
for label, weights in (("recency only", (1, 0, 0)), ("all three", (1, 1, 1))):
    best = max(memories, key=lambda m: score(m, query, weights))
    print(f"{label:13}: {best[0]}")
```

```output
recency only : had idli for breakfast
all three    : is allergic to peanuts
```

Ordering dinner, the allergy matters more than yesterday's breakfast.

```bench
id: memory-retrieval-rag
title: Which memory comes back
fallback: Change the weights and see which memory is retrieved.
```

Safety-critical facts should not depend on winning a ranking: **always include them**.

## Reading the two rankings

By recency alone, breakfast wins: it is a day old. With all three signals the allergy wins: recency 0.99²⁰⁰ ≈ 0.13, plus importance 1.0, plus relevance 0.5, against 0.99, 0.1 and 0.5 for breakfast. The weights are a choice, and a different choice gives a different memory, so test retrieval on real situations where you know what should come back. Where importance comes from also matters: in the Generative Agents study a model rated it, which is convenient and can be wrong.

## Practise

<details><summary>What goes wrong if old and new addresses are both stored?</summary>
Either may be retrieved. Update or retire the old one.
</details>

## Key terms

* **Recency decay:** lowering a memory's score as it ages.
