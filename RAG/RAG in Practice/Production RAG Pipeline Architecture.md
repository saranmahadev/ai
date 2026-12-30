In production, indexing runs in the background and answering runs on demand, with monitoring around both.

**You need:** [[Anatomy of a RAG Pipeline]] and [[Re-Ranking Retrieved Results]].

![Ingestion feeds the index; the query service searches it, re-ranks, calls the model and logs.](_figures/production.svg)

## Two paths, two sets of demands

**Ingestion** runs when documents change. It must be repeatable, handle broken files without stopping and remove what was deleted. It can be slow. The **query path** runs while someone waits, so it has a time budget, and every dependency in it can fail.

Keeping them apart lets you rebuild an index without affecting users.

## Where time goes

```python
stages = {"rewrite query": 300, "embed": 20, "search": 30, "re-rank": 150, "generate first token": 500, "generate rest": 2500}
total = sum(stages.values())
for name, ms in stages.items():
    print(f"{name:22} {ms:5} ms  {ms / total:4.0%}")
print(f"first words after {total - stages['generate rest']} ms")
```

```output
rewrite query            300 ms    9%
embed                     20 ms    1%
search                    30 ms    1%
re-rank                  150 ms    4%
generate first token     500 ms   14%
generate rest           2500 ms   71%
first words after 1000 ms
```

(Illustrative timings.) Generation dominates; **stream** it. Run independent searches in parallel.

```bench
id: pipeline-latency-breakdown
title: Find the slow stage
fallback: Change each stage's time and see the total.
```

## Reading the timings

The total is 3.5 s, but the person sees words after 1 s if the answer is streamed, which changes how slow it feels. Search and embedding are 2% together: optimising them would be invisible. The query rewrite costs 300 ms before anything else can start, so ask whether it earns that in measured quality.

## What production adds

Timeouts and fallbacks for every dependency, versioned prompts and indexes, permission checks, logs of question, passages and answer (with personal data protected), and dashboards for quality, cost and delay.

## Practise

<details><summary>The re-ranker is down. What should happen?</summary>
Answer from the first-stage results and record that quality is degraded, rather than fail.
</details>

## Key terms

* **Ingestion:** getting documents parsed, embedded and indexed.
