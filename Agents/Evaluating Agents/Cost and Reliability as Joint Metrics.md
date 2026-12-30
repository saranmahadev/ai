Ask what a **successful** task costs, including the failures and the checking.

**You need:** [[Success-Rate Metrics and Their Blind Spots]].

## Why neither number is enough

The cheapest agent may fail often, and every failure costs a retry, a review or a damaged customer. The most accurate may cost more than the task is worth. Dividing total expected cost by successes puts both on one scale.

## Cost per success

```python
def per_success(cost, success, review=0.0, failure_cost=0.0):
    return (cost + review + (1 - success) * failure_cost) / success

for name, cost, success in (("small model", 0.02, 0.60), ("large model", 0.10, 0.92)):
    print(f"{name}: ${per_success(cost, success):.3f} alone, ${per_success(cost, success, failure_cost=2.0):.2f} if a failure costs $2")
```

```output
small model: $0.033 alone, $1.37 if a failure costs $2
large model: $0.109 alone, $0.28 if a failure costs $2
```

(Illustrative figures.) The cheap agent wins only while its failures are free.

## Reading the figures

Ignoring failures, the small model is over three times cheaper per success ($0.033 against $0.109). If a failure costs $2, it becomes almost five times **dearer** ($1.37 against $0.28), because it fails 40% of the time. The decision turned entirely on a number that no benchmark reports: what a mistake costs **you**. Estimate it, even roughly, and see whether the choice changes across a sensible range.

## Plot both

Compare agents as points of (cost, success). Drop any that is beaten on both. Include time, and **time horizon**: [METR](https://arxiv.org/abs/2503.14499) (2025) measures the length, in human time, of tasks agents finish half the time.

## Practise

<details><summary>What cost is most often left out?</summary>
A person's time checking and fixing the results.
</details>

## Key terms

* **Cost per success:** total expected cost divided by successful tasks.
