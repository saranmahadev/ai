**Metadata** is what you know about a chunk besides its words: source, date, section, who may see it.

**You need:** [[Semantic and Structure-Aware Chunking]].

## What similarity cannot see

An embedding captures what a passage is about. It barely separates "2023 travel rules" from "2026 travel rules", or a draft from the approved version, or your team's policy from another's. Those distinctions are facts **about** the text, so store them beside it and filter or sort on them.

## Attach it, then use it

```python
from datetime import date
chunks = [
    {"text": "Meals: 1200 rupees a day.", "doc": "travel-2023", "updated": date(2023, 4, 1), "groups": {"all"}},
    {"text": "Meals: 1500 rupees a day.", "doc": "travel-2026", "updated": date(2026, 4, 1), "groups": {"all"}},
    {"text": "Director meals: no limit.",  "doc": "exec",        "updated": date(2026, 1, 1), "groups": {"directors"}},
]

def visible(chunks, user_groups):
    return [c for c in chunks if c["groups"] & user_groups]

def latest_per_policy(chunks):
    best = {}
    for c in chunks:
        key = c["doc"].split("-")[0]
        if key not in best or c["updated"] > best[key]["updated"]:
            best[key] = c
    return list(best.values())

for c in latest_per_policy(visible(chunks, {"all"})):
    print(c["doc"], "|", c["text"])
```

```output
travel-2026 | Meals: 1500 rupees a day.
```

Similarity cannot tell which of two near-identical rules is current. A date can.

## Reading the run

Three chunks match a question about meals. The permission filter removes the directors' rule **before** anything is ranked, and of the two remaining travel policies the 2026 one wins. Deriving the policy name from the document id is fragile; record it as its own field. Extraction by a model is convenient and sometimes wrong, so do not let an unchecked guess decide who may see a document.

## Where it comes from

File system and database fields, headings, and extraction by rules or a model (dates, product names). You can also **enrich** a chunk with text that helps it be found: a title, a short summary, or the questions it answers. [Contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) prepends a model-written sentence situating each chunk.

**Permissions are metadata too,** and must be enforced by the search itself ([[Security and Data Leakage in RAG]]).

## Practise

<details><summary>Why record the source of every chunk?</summary>
To cite it, to update or delete it, and to debug a bad answer.
</details>

## Key terms

* **Enrichment:** adding information to a chunk to make it easier to find or use.
