The best model is the **cheapest one that passes your tests**, within your time and privacy limits.

**You need:** [[Leaderboards and Their Limits]] and [[Cost and Latency of LLM APIs]].

## The order of questions

First remove models that fail a requirement: accuracy on **your** eval set, latency, data rules, licence. Only then compare cost among the survivors. Comparing prices first favours models that cannot do the job.

## Filter, then compare

```python
models = [  # name, pass rate on YOUR eval, $ per 1,000 requests, seconds, can self-host
    ("large", 0.97, 40.0, 6.0, False), ("medium", 0.94, 8.0, 2.5, False),
    ("small", 0.86, 1.0, 1.0, False), ("local", 0.90, 3.0, 3.0, True),
]
need_pass, max_seconds = 0.90, 4.0
for name, rate, dollars, seconds, local in models:
    ok = rate >= need_pass and seconds <= max_seconds
    print(f"{name:7} {'ok ' if ok else 'no '} ${dollars / rate:5.1f} per 1,000 correct answers" + ("  (self-hosted)" if local else ""))
```

```output
large   no  $ 41.2 per 1,000 correct answers
medium  ok  $  8.5 per 1,000 correct answers
small   no  $  1.2 per 1,000 correct answers
local   ok  $  3.3 per 1,000 correct answers  (self-hosted)
```

## Reading the table

Small is cheapest per correct answer and does not pass, so it is out. Of those that pass, the self-hosted model at $3.3 beats medium at $8.5 and large is marked as failing a requirement despite its quality. "Cost per correct answer" also hides what a wrong one costs; where errors are expensive, accuracy matters far more than price.

## Beyond the table

Where data goes, the licence, how often the version changes, and what happens on failure. A **router** can send easy requests to a small model and hard ones to a large one.

```bench
id: model-choice-weighted
title: Weigh the criteria
fallback: Change how much quality, cost and speed matter and see which model wins.
```

## Practise

<details><summary>When would you re-run this choice?</summary>
When models, prices or your requirements change, which is often.
</details>

## Key terms

* **Routing:** choosing a model per request.
