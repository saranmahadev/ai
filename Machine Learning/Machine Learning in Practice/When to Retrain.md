The model was good in January. It's October. Should you train it again? Too seldom, and it grows stale. Too often, and every new version is a chance to break something. There's a way to decide with numbers.

**You need:** [[Deployment and Monitoring]] and [[Distribution Shift]].

## Ask the past

You have old data with dates. So you can play through what **would have** happened. Train on everything up to March. Test on April, May, June and so on. The curve tells you how quickly a model ages.

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
rng = np.random.default_rng(0)
months, per = 36, 600
base, other = np.linalg.qr(rng.normal(size=(6, 2)))[0].T             # two directions at right angles
def month(m):
    w = 2.5 * (np.cos(0.05 * m) * base + np.sin(0.05 * m) * other)   # tastes turn slowly, month by month
    X = rng.normal(size=(per, 6))
    return X, (rng.random(per) < 1 / (1 + np.exp(-1.5 * X @ w))).astype(int)
data = [month(m) for m in range(months)]

def train(first, last):
    X, y = zip(*data[first:last])
    return LogisticRegression().fit(np.vstack(X), np.concatenate(y))

ages = {a: np.mean([train(max(0, t - 6), t).score(*data[t + a]) for t in range(6, months - 12)]) for a in (0, 3, 6, 12)}
for a, s in ages.items():
    print(f"model is {a:2} months old: accuracy {s:.3f}")
```

```output
model is  0 months old: accuracy 0.853
model is  3 months old: accuracy 0.831
model is  6 months old: accuracy 0.796
model is 12 months old: accuracy 0.720
```

Now you can weigh it up. Each point of accuracy is worth something, and each retraining costs something. If half a year loses two points, and two points are worth little, leave it alone.

## Old data: keep or drop?

More data is better, but old data describes an old world. Ask the past about this too:

```python
for window in (1, 3, 6, 12, 24):
    s = np.mean([train(t - window, t).score(*data[t]) for t in range(24, months)])
    print(f"trained on the last {window:2} months: {s:.3f}")
```

```output
trained on the last  1 months: 0.859
trained on the last  3 months: 0.861
trained on the last  6 months: 0.853
trained on the last 12 months: 0.829
trained on the last 24 months: 0.763
```

There is a best window. One month is too little to learn from, and two years carry too much of yesterday. Instead of cutting, you can also let old examples count for less.

## Three ways of deciding

| | Good when | Weakness |
| --- | --- | --- |
| **By the calendar**, every month | change is steady | too late for a sudden break, useless in quiet times |
| **On an alarm**, when the score drops | answers come quickly | you notice only when harm is done |
| **On new data**, such as 10% more | the data is still growing | says nothing about change |

Most teams take the calendar, and add an alarm.

If answers come late, watch the inputs. But not every shift in the inputs hurts, and some harm comes without any. An alarm on inputs is a reason to **look**, and not by itself a reason to retrain.

## A new model is a new model

Retraining isn't routine maintenance, like changing oil. The new version has learned something different. So it goes through the same gates as the first:

1. The same tests, and the same minimum scores, **for each group of users** too.
2. Compare it with the running one on the **newest** data. If it's not better, don't swap.
3. Let it run alongside without using its answers, or give it a small share first.
4. Keep the old one ready, so you can go back in a minute.
5. Write down which data, code and settings went in ([[Experiment Tracking]]).

## The loop that feeds on itself

Your model decides who gets a loan. Later you train on the loans that were granted. So you never learn about those it refused, and its prejudices harden. Or a recommender learns from clicks on what it recommended itself.

The remedy: act at random in a small share of cases, and learn from those.

## When retraining isn't the cure

* The **feature broke**: a supplier changed the units. Fix that. Training on broken data makes it permanent.
* The **question changed**: what counts as fraud is now defined differently. You need new labels.
* The world is **unlike anything before**, as in spring 2020. The last months tell you nothing. Use simple rules until things settle.

## Practise

<details><summary>A model is retrained every night automatically and deployed without a check. What can happen?</summary>
One night with faulty data gives a faulty model, in use by morning. Put a test between training and use.
</details>

<details><summary>Accuracy fell from 92% to 88% within one day. Retrain?</summary>
First find out why. Such a sudden drop points to a broken input, and not to a world that has slowly changed.
</details>

## Key terms

* **Staleness:** how much a model has lost since it was trained.
* **Backtest:** playing through the past as if you had been there.
* **Feedback loop:** a model being trained on data that its own decisions have shaped.
