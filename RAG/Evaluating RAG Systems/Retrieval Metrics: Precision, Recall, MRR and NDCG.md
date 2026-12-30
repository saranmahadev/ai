Before judging answers, judge **retrieval**: did the right passages come back, and how high?

**You need:** [[Precision, Recall and F1]].

## Why judge retrieval alone

If the needed passage never reaches the model, no prompt or model change can fix the answer. Retrieval metrics are also cheap: once questions are labelled with their passages, they run in seconds with no model calls.

## Four numbers from one ranking

```python
import math
ranking = [0, 1, 0, 1, 0, 0, 0, 0, 0, 0]        # 1 = relevant, best first
total_relevant = 3                               # one relevant passage was never retrieved

def precision(k): return sum(ranking[:k]) / k
def recall(k):    return sum(ranking[:k]) / total_relevant
def reciprocal_rank(): return next((1 / i for i, r in enumerate(ranking, 1) if r), 0)
def ndcg(k):
    dcg = sum(r / math.log2(i + 1) for i, r in enumerate(ranking[:k], 1))
    ideal = sum(1 / math.log2(i + 1) for i in range(1, min(k, total_relevant) + 1))
    return dcg / ideal

for k in (1, 3, 5):
    print(f"k={k}: precision {precision(k):.2f}  recall {recall(k):.2f}  NDCG {ndcg(k):.2f}")
print(f"reciprocal rank {reciprocal_rank():.2f}")
```

```output
k=1: precision 0.00  recall 0.00  NDCG 0.00
k=3: precision 0.33  recall 0.33  NDCG 0.30
k=5: precision 0.40  recall 0.67  NDCG 0.50
reciprocal rank 0.50
```

| Metric | Asks | Matters when |
| --- | --- | --- |
| recall@k | were the needed passages found? | **first**: a missing fact cannot be used |
| precision@k | how much of what we send is useful? | the window is costly |
| MRR | how high is the first hit? | one passage is enough |
| NDCG | are better ones higher? | relevance comes in grades |

MRR averages the reciprocal rank over many questions.

```bench
id: retrieval-ranking-metrics
title: Move the relevant results
fallback: Change which positions are relevant and watch the metrics.
```

## Reading the values

Relevant passages sit at positions 2 and 4, and a third relevant one was never returned. At k = 1 everything is zero. By k = 5 two of five results are relevant (precision 0.40) and two of the three needed are present (recall 0.67). The first hit is at position 2, so the reciprocal rank is 1/2. NDCG gives each hit 1/log₂(position + 1) and divides by the best possible arrangement, so moving a relevant passage up raises it even when precision and recall do not change.

Labels are the weak point. A passage nobody marked as relevant counts as a miss even if it answers the question, so review "failures" before trusting them.

## Practise

<details><summary>Recall@5 is 0.67. Can generation be perfect?</summary>
Not for answers needing the missing third passage.
</details>

## Key terms

* **Relevance judgement:** a label saying a passage helps answer a question.
