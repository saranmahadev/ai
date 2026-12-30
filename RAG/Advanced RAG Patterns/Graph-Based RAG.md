Some questions are about **connections**, or about a whole collection, which a handful of similar passages cannot answer. A **knowledge graph** stores entities and relations explicitly.

**You need:** [[Multi-Hop and Iterative Retrieval]].

## Walk the relations

```python
edges = [("Asha", "works in", "Pune"), ("Pune", "has meal limit", "1500"), ("Asha", "reports to", "Ravi"),
         ("Ravi", "works in", "Mumbai"), ("Mumbai", "has meal limit", "1800")]

def facts_within(start, hops):
    frontier, found = {start}, []
    for _ in range(hops):
        step = [(s, r, o) for s, r, o in edges if s in frontier and (s, r, o) not in found]
        found += step
        frontier = {o for _, _, o in step}
    return found

for hops in (1, 2, 3):
    print(f"{hops} hop(s):", [f"{s} {r} {o}" for s, r, o in facts_within("Asha", hops)])
```

```output
1 hop(s): ['Asha works in Pune', 'Asha reports to Ravi']
2 hop(s): ['Asha works in Pune', 'Asha reports to Ravi', 'Pune has meal limit 1500', 'Ravi works in Mumbai']
3 hop(s): ['Asha works in Pune', 'Asha reports to Ravi', 'Pune has meal limit 1500', 'Ravi works in Mumbai', 'Mumbai has meal limit 1800']
```

```bench
id: graph-rag-traversal
title: Follow the edges
fallback: Step outward from an entity and watch related facts accumulate.
```

## Summarising a whole collection

[Microsoft's GraphRAG (Edge and others, 2024)](https://arxiv.org/abs/2404.16130) extracts a graph with a language model, groups it into communities, and summarises each in advance, to answer questions such as "what are the main themes?".

## Not worth it when

Questions are answered by one passage. Building the graph costs many model calls, extraction makes mistakes, and it must be kept up to date.

## Practise

<details><summary>Why can too many hops hurt?</summary>
The neighbourhood grows quickly and fills the context with irrelevant facts.
</details>

## Key terms

* **Knowledge graph:** entities joined by labelled relations.
