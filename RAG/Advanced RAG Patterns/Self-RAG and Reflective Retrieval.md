Not every question needs a search, and not every result deserves trust. A **reflective** system decides **whether** to retrieve and then **checks** what it got and wrote.

**You need:** [[Anatomy of a RAG Pipeline]].

## Why not always retrieve

A fixed pipeline searches even for "thank you", and passes whatever it finds to the model, which may then try to use it. It also trusts the first answer. Adding decision points lets the system skip needless search, retry a poor one and catch an unsupported claim.

## The decisions

```python
def answer(question, needs_facts, passages_relevant, draft_supported):
    if not needs_facts:
        return "answer directly"
    if not passages_relevant:
        return "rewrite the query and search again"
    if not draft_supported:
        return "revise the answer against the passages"
    return "return the answer with citations"

for case in (("What is 17 × 3?", False, False, False), ("Meal limit in Pune?", True, False, False),
             ("Leave days?", True, True, False), ("Leave days?", True, True, True)):
    print(f"{case[0]:22} → {answer(*case)}")
```

```output
What is 17 × 3?        → answer directly
Meal limit in Pune?    → rewrite the query and search again
Leave days?            → revise the answer against the passages
Leave days?            → return the answer with citations
```

```bench
id: self-rag-routing
title: Retrieve or not
fallback: Change the confidence thresholds and see which questions trigger retrieval.
```

## Reading the four traces

Arithmetic needs no documents. A bad first retrieval leads to a rewritten query. An answer that the passages do not support is revised. A good one is returned with citations. Each check is another judgement that can err in **both** directions: skipping a search that was needed is worse than doing an unneeded one, so measure both, and limit how many times the loop may retry.

## The paper's version

[Self-RAG (Asai and others, 2023)](https://arxiv.org/abs/2310.11511) fine-tunes a model to emit special **reflection tokens** saying whether to retrieve, whether a passage is relevant and whether the output is supported. Simpler systems do the same with separate prompts.

## Not worth it when

Nearly every question needs retrieval anyway, or extra model calls break your latency budget. The checks are also a model's judgement and can be wrong.

## Practise

<details><summary>What must limit the "search again" loop?</summary>
A maximum number of tries, then an honest "I could not find it".
</details>

## Key terms

* **Reflection:** the system assessing its own inputs or output.
