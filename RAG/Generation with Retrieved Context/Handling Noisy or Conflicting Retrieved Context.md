Retrieved passages can be irrelevant, outdated or contradict each other. Decide the rule **before** the model has to guess.

**You need:** [[Metadata Extraction and Enrichment]] and [[Metadata Filtering and Hybrid Indexes]].

## Why the model should not decide

Shown two figures, a model may pick the first, the last or the more familiar, or average them into a third that appears nowhere. Which source governs is a matter of **your organisation's rules**, so write the rule in code and pass the model a resolved set.

## Resolve with metadata

```python
from datetime import date
passages = [
    {"value": "1200 a day", "source": "old handbook", "date": date(2023, 4, 1), "authority": 2},
    {"value": "1500 a day", "source": "policy circular", "date": date(2026, 4, 1), "authority": 2},
    {"value": "2000 a day", "source": "chat message", "date": date(2026, 6, 1), "authority": 0},
]
newest = max(passages, key=lambda p: p["date"])
best = max(passages, key=lambda p: (p["authority"], p["date"]))
print("newest wins:   ", newest["value"], "from the", newest["source"])
print("authority, then date:", best["value"], "from the", best["source"])
```

```output
newest wins:    2000 a day from the chat message
authority, then date: 1500 a day from the policy circular
```

"Newest wins" picks up a stray chat message. **Authority first** is usually right, and that ranking is a decision people must make.

## Reading the two answers

Sorting by date alone chooses the chat message with 2000. Ranking authority first chooses the circular with 1500, which also supersedes the older handbook. The result is only as good as the authority labels, and someone has to own them. Keep the losing passages in the log, so that a disputed answer can be explained.

## When rules cannot decide

Say that the sources disagree, give both with dates, and point to who can settle it.

## Noise

Filter by score, re-rank, and ask the model to ignore irrelevant passages. Irrelevant but similar-looking text measurably distracts models ([Shi and others, 2023](https://arxiv.org/abs/2302.00093)).

## Practise

<details><summary>Where should superseded documents go?</summary>
Removed from the index, or marked as superseded and filtered out.
</details>

## Key terms

* **Provenance:** where a passage came from and when.
