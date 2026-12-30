Retrieve **many** candidates cheaply, then let an accurate model pick the **few** that go into the prompt.

**You need:** [[Cross-Encoders and Re-Rankers]].

![A funnel: a million passages, a hundred candidates, five sent to the model.](_figures/funnel.svg)

## Why two stages

The first search is built to be fast over everything and accepts being rough. Its job is **not to lose** the right passage. The re-ranker sees only the survivors and can afford to read each with the question. Recall is decided by the first stage, precision by the second.

## What it changes

```python
candidates = [  # (passage, first-stage score, re-ranker score, truly relevant)
    ("old leave policy", 0.82, 0.30, False), ("leave policy 2026", 0.79, 0.95, True),
    ("leave the building in a fire", 0.77, 0.02, False), ("carry-over rule", 0.64, 0.88, True),
    ("parental leave", 0.62, 0.40, False),
]
for name, column in (("first stage", 1), ("re-ranked", 2)):
    top = sorted(candidates, key=lambda c: -c[column])[:2]
    print(f"{name:12} top 2: {[c[0] for c in top]}  relevant: {sum(c[3] for c in top)}/2")
```

```output
first stage  top 2: ['old leave policy', 'leave policy 2026']  relevant: 1/2
re-ranked    top 2: ['leave policy 2026', 'carry-over rule']  relevant: 2/2
```

(Scores are made up to show the step.)

## Reading the example

The first stage put the old policy at the top: it uses the same words. The re-ranker moved the 2026 policy and the carry-over rule up. A real re-ranker reads meaning, but it has no sense of date unless the date is in the text, so outdated documents are better removed by metadata than left for ranking to sort out.

## How many candidates?

More candidates find more relevant passages, at linear cost.

```bench
id: rerank-funnel-cost
title: Size the funnel
fallback: Change how many candidates are re-ranked and see cost and coverage.
```

## Not worth it when

The first stage already puts the answer at the top, the latency budget is tight, or you can simply send the model more passages. Measure recall before and after.

## Practise

<details><summary>Relevant passages are at rank 150 and you re-rank 100. What helps?</summary>
Better first-stage retrieval, or a larger candidate set. Re-ranking cannot reach them.
</details>

## Key terms

* **Candidate set:** the passages passed to the re-ranker.
