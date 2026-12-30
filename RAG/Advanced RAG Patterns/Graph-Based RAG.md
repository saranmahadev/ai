Some questions are about **connections**, or about a whole collection, which a handful of similar passages cannot answer. A **knowledge graph** stores entities and relations explicitly.

**You need:** [[Multi-Hop and Iterative Retrieval]].

## What a graph adds

Similar-passage search answers "what text is like this question?". A graph answers "what is connected to this?", following named relations that may be spread over documents which never mention each other.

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

## Reading the hops

One hop gives Asha's office and manager. Two add the office's meal limit and the manager's office. Three reach the manager's limit. The answer to "what is the meal limit where Asha's manager works?" needs exactly that chain. Note how quickly the facts grow with each hop: in a real graph with many links per entity, the walk must be restricted to relevant relations or the prompt fills with noise.

## The hard part is building it

The walk above is easy because someone wrote clean edges. Extracted from documents, one person appears under several names.

```python
messy = edges + [("R. Kumar", "approves", "travel claims")]       # the same person as Ravi
print("before merging:", [o for s_, r, o in facts_within("Asha", 3) if r == "approves"])

def approves_after(aliases):
    merged = [(aliases.get(s_, s_), r, aliases.get(o, o)) for s_, r, o in messy]
    boss = next(o for s_, r, o in merged if s_ == "Asha" and r == "reports to")
    return [o for s_, r, o in merged if s_ == boss and r == "approves"]

print("not merged:    ", approves_after({}))
print("merged:        ", approves_after({"R. Kumar": "Ravi"}))
```

```output
before merging: []
not merged:     []
merged:         ['travel claims']
```

Without knowing that "R. Kumar" is Ravi, the graph holds the fact and cannot reach it, and nothing reports an error. Merging names wrongly is just as bad: two different people called Ravi would share each other's facts. This step, **entity resolution**, usually decides the quality of the whole system.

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
