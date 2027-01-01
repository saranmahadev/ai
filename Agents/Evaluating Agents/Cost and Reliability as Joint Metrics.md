A cheap agent that fails often can be the expensive choice. Cost and success only mean something **together**, and what joins them is the price of a failure.

**You need:** [[Success-Rate Metrics and Their Blind Spots]].

## Cost per success

Suppose every task is retried until it succeeds. With success probability s, that takes 1/s attempts on average, of which (1 − s)/s are failures. If an attempt costs c, and cleaning up a failure costs F, each finished task costs

$$\frac{c + (1 - s)\,F}{s}$$

```python
def per_success(cost, success, failure_cost=0.0):
    return (cost + (1 - success) * failure_cost) / success

agents = {"small model": (0.02, 0.60), "large model": (0.10, 0.92)}
for failure_cost in (0, 0.10, 2.00):
    row = "   ".join(f"{name} ${per_success(*a, failure_cost):.3f}" for name, a in agents.items())
    print(f"a failure costs ${failure_cost:.2f}:  {row}")
```

```output
a failure costs $0.00:  small model $0.033   large model $0.109
a failure costs $0.10:  small model $0.100   large model $0.117
a failure costs $2.00:  small model $1.367   large model $0.283
```

(Illustrative prices.) When failures are free, the small model is three times cheaper. When a failure costs $2, it is almost five times **dearer**. Nothing about either agent changed.

## Find the crossing point

The useful question is therefore not "what does a failure cost?", which nobody knows exactly, but "**above what cost** does my choice change?"

```python
c1, s1 = agents["small model"]
c2, s2 = agents["large model"]
crossing = (c2 / s2 - c1 / s1) / ((1 - s1) / s1 - (1 - s2) / s2)
print(f"the large model is cheaper once a failure costs more than ${crossing:.2f}")
```

```output
the large model is cheaper once a failure costs more than $0.13
```

Thirteen cents. Half a minute of a person's time looking at a failed run costs more than that, so the decision is easy even though the exact figure is unknown. When the crossing point falls in the middle of your plausible range, it is worth measuring properly.

## What belongs in the cost

Model calls are the visible part. Also count:

* **checking**: if a person must read every result, successes cost money too;
* **time**: an agent that takes an hour may miss the moment it was useful;
* **harm**: a wrong refund or a lost customer, which a retry does not repair.

The formula assumes failures are **noticed** and retried. An unnoticed failure is the dearest kind, because its cost arrives later and somewhere else.

## Choosing among many

Plot each agent as a point, cost across and success up. Cross out any agent that another beats on **both**. What remains is the **frontier**, and choosing along it is a decision about your task, not about the agents.

Length of task matters as well. An agent that is reliable for five-minute jobs may be hopeless at two-hour ones. [METR](https://arxiv.org/abs/2503.14499) (2025) turned this into a measure: the length, in human working time, of tasks an agent completes half the time. Half is a low bar for real work; the length it can manage 95% of the time is much shorter.

## Practise

<details><summary>Which cost is most often left out?</summary>
A person's time checking and repairing the results.
</details>

<details><summary>Agent X costs $0.30 and succeeds 80%. Agent Y costs $0.25 and succeeds 85%. Which is on the frontier?</summary>
Only Y. It is both cheaper and more successful, so there is no task for which X is the better choice on these two measures.
</details>

## Key terms

* **Cost per success:** total expected cost divided by successful tasks.
* **Frontier:** the options that no other option beats on every measure.
