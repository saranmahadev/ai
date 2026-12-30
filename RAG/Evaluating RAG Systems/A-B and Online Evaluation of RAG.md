Offline tests use yesterday's questions. An **A/B test** shows real users two versions and compares what happens.

**You need:** [[Hypothesis Testing and P-values]] and [[End-to-End RAG Evaluation Frameworks]].

## Is the difference real?

```python
from math import sqrt, erfc
def compare(good_a, n_a, good_b, n_b):
    pa, pb = good_a / n_a, good_b / n_b
    pooled = (good_a + good_b) / (n_a + n_b)
    z = (pb - pa) / sqrt(pooled * (1 - pooled) * (1 / n_a + 1 / n_b))
    return pa, pb, erfc(abs(z) / sqrt(2))

for n in (200, 2000):
    pa, pb, p = compare(int(0.70 * n), n, int(0.74 * n), n)
    print(f"{n:5} per group: A {pa:.0%}  B {pb:.0%}  p = {p:.3f}")
```

```output
  200 per group: A 70%  B 74%  p = 0.373
 2000 per group: A 70%  B 74%  p = 0.005
```

The same four-point gain is noise at 200 users and clear at 2,000. Decide the sample size **before** starting.

```bench
id: ab-test-significance
title: How many users
fallback: Change group size and success rates and watch the p-value.
```

## What to measure

Thumbs ratings are rare and biased. Add: was the question asked again, was a ticket opened, was a citation clicked, was time saved. Watch **guardrails** too: latency, cost, complaints.

## Practise

<details><summary>Why not stop as soon as the p-value dips below 0.05?</summary>
Repeated peeking finds false differences far more often than 5% of the time.
</details>

## Key terms

* **Guardrail metric:** something that must not get worse.
