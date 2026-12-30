Real questions carry conditions: only this year, only my team. Filtering can happen **before** or **after** the vector search, and the difference matters.

**You need:** [[Vector Databases and Index Management]] and [[Metadata Extraction and Enrichment]].

## Why the order matters

The search returns the k nearest **of everything**. If the filter then discards most of them, little is left, although many allowed passages sit just further down the list.

## Post-filtering can come back empty

```python
import numpy as np
rng = np.random.default_rng(0)
n = 100_000
for match_rate in (0.5, 0.05, 0.001):
    matches = rng.random(n) < match_rate                       # which rows satisfy the filter
    scores = rng.random(n)
    top10 = np.argsort(-scores)[:10]
    print(f"filter keeps {match_rate:6.1%}: post-filtering 10 hits leaves {matches[top10].sum():2} results")
```

```output
filter keeps  50.0%: post-filtering 10 hits leaves  3 results
filter keeps   5.0%: post-filtering 10 hits leaves  0 results
filter keeps   0.1%: post-filtering 10 hits leaves  0 results
```

| Method | How | Weakness |
| --- | --- | --- |
| post-filter | search, then discard | may return too few |
| pre-filter | restrict, then search | exact scan if few match; can break graph indexes |
| filtered index | the search checks the condition as it walks | needs database support |

```bench
id: prefilter-vs-postfilter
title: Filter first or last
fallback: Change how selective the filter is and compare results.
```

**Permissions must be applied as a pre-filter** by the search system, never left to the model ([[Security and Data Leakage in RAG]]).

## Reading the numbers

When half the passages pass the filter, ten hits shrink to 3 here; a random half would leave about 5, and results vary. At 5% nothing survives, although 5% of a large collection is thousands of passages. Asking for more hits first helps only up to a point. The stricter the filter, the more the search itself must apply it. When very few vectors match, comparing the query with just those, exactly, is often both fastest and complete.

## Practise

<details><summary>With a filter matching 50 rows out of ten million, which method?</summary>
Pre-filter and compare those 50 exactly.
</details>

## Key terms

* **Selectivity:** the share of rows a filter keeps.
