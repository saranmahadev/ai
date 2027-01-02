In testing, the model was excellent. In use, it's mediocre. The code is the same, the data is the same. At last someone finds it. "Purchases in the last 30 days" was computed in two places, and the two don't agree. This is called **training–serving skew**, and it's one of the commonest reasons why good models disappoint.

**You need:** [[Pipelines and Leakage]] and [[Deployment and Monitoring]].

## How it happens

For training, an analyst writes a query over a large table. For use, an engineer writes the same thing again in another language, over live data, in a few milliseconds.

"The same thing" hides a hundred small decisions. Does today count? Are returns subtracted? Midnight in which time zone? What if there were no purchases: 0, or missing?

No test of the model finds this, since the model isn't at fault. Nothing crashes.

## Once, and for both

A **feature store** is an answer in three parts:

1. **One definition.** Each feature is written down once, with a name, an owner and a description.
2. **A store for history**, to build training tables from.
3. **A quick store** with the newest value for each customer, for live use. It's filled by the same definition.

Small teams can have the first part without buying anything: one function, in one file, used by both. That alone removes most of the trouble.

## What was known at that moment?

The store for history has to solve something subtler. You train on a purchase from 10 March. What was the customer's rating **then**? Not today's. Today's may already contain the result you want to predict. That would be a leak ([[Pipelines and Leakage]]).

So for each event, take the last value known **before** it:

```python
import pandas as pd
ratings = pd.DataFrame({"customer": [1, 1, 1, 2, 2],
                        "day": pd.to_datetime(["2026-01-05", "2026-03-01", "2026-03-20", "2026-02-10", "2026-04-01"]),
                        "rating": [4, 5, 1, 3, 2]})
events = pd.DataFrame({"customer": [1, 2, 1], "day": pd.to_datetime(["2026-03-10", "2026-03-15", "2026-03-25"]), "left": [0, 0, 1]})

right = pd.merge_asof(events.sort_values("day"), ratings.sort_values("day"), on="day", by="customer")
latest = ratings.sort_values("day").groupby("customer").rating.last()
right["rating_today"] = right.customer.map(latest)
print(right.to_string(index=False))
```

```output
 customer        day  left  rating  rating_today
        1 2026-03-10     0       5             1
        2 2026-03-15     0       3             2
        1 2026-03-25     1       1             1
```

On 10 March, customer 1 had a 5. The 1 came ten days later, perhaps because they were already unhappy. A model trained on the last column would look clever, and would be reading the future.

`merge_asof` is the tool: it joins each row with the latest one that isn't later. This is called a **point-in-time** join.

## And how late is the live value?

In use, a value may be an hour old, because the quick store is filled every hour. If you train on perfectly fresh values, the model relies on something it won't get. So build the delay into the history: use what the **live store** would have shown at that moment.

## Check that both agree

Log the features the model really received in use. The next day, compute the same rows from history, and compare. This one test finds more faults than most others:

```python
import numpy as np
live = np.array([3, 0, 7, 2, 5]); history = np.array([3, np.nan, 7, 1, 5])
same = (live == history)
print(f"{same.mean():.0%} agree; differing rows: {np.flatnonzero(~same).tolist()}")
```

```output
60% agree; differing rows: [1, 3]
```

One row was 0 live and missing in the history. Another was off by one: probably the question whether today counts.

## Do you need one?

| Situation | Enough |
| --- | --- |
| one model, predictions once a night | one shared function |
| several models with the same inputs | shared functions, and a table with dates |
| many teams, live answers in milliseconds | a feature store |

It's one more system to run. Bought too early, it solves a problem you don't have. But the two habits, **one definition** and **as known at the time**, are worth it from the first day.

## Practise

<details><summary>Why is it dangerous to overwrite a customer's rating when it changes?</summary>
The past is lost. You can no longer find out what was known in March, and can't build an honest training table.
</details>

<details><summary>Live, a missing value becomes 0. In training, such rows were dropped. What is the effect?</summary>
The model meets a 0 that meant something else in training, or never occurred. Its answers for those customers are arbitrary.
</details>

## Key terms

* **Training–serving skew:** a feature that means something different in use than in training.
* **Point-in-time join:** matching each event with what was known just before it.
* **Feature store:** one place that defines features, and supplies them for training and for live use.
