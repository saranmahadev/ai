How long until a customer leaves, a machine fails, or a patient relapses? For many of them **it has not happened yet**. **Survival analysis** uses what you know about them instead of throwing it away.

**You need:** [[Naive Bayes]].

## Censoring

A customer who joined 8 months ago and is still here has a lifetime of **at least** 8 months. That record is **censored**. Two tempting shortcuts are both wrong: dropping censored customers, and counting their time so far as the whole lifetime.

```python
import numpy as np
rng = np.random.default_rng(0)
life = rng.exponential(12, 5000)              # true months until leaving
watched = rng.uniform(0, 24, 5000)            # how long we have known each customer
time = np.minimum(life, watched)
left = life <= watched                        # False = still a customer (censored)

print(f"censored: {np.mean(~left):.0%}")
print(f"true median lifetime:           {np.median(life):5.1f} months")
print(f"median of those who left:       {np.median(time[left]):5.1f}")
print(f"median of all times as seen:    {np.median(time):5.1f}")

def kaplan_meier(time, event):
    order = np.argsort(time)
    at_risk, s, curve = len(time), 1.0, []
    for t, e in zip(time[order], event[order]):
        if e:
            s *= 1 - 1 / at_risk              # chance of getting past this moment
        at_risk -= 1
        curve.append((t, s))
    return curve

median = next(t for t, s in kaplan_meier(time, left) if s <= 0.5)
print(f"Kaplan-Meier median:            {median:5.1f}")
```

```output
censored: 43%
true median lifetime:             8.3 months
median of those who left:         4.3
median of all times as seen:      5.3
Kaplan-Meier median:              8.2
```

## How Kaplan-Meier works

The chance of surviving 6 months is the chance of surviving month 1, **times** the chance of surviving month 2 given you got that far, and so on. Each step uses everyone **still being watched** then. A censored customer counts up to the moment they were last seen, then drops out of the count.

Both shortcuts came out far too short. The estimate matches the truth.

## Comparing groups and using features

* Plot one curve per group, and test the difference with the **log-rank test**.
* The **Cox model** asks how features change the **hazard**, the risk of the event right now among those who have not had it. A hazard ratio of 2 for "monthly plan" means twice the momentary risk, **not** half the lifetime. Cox assumes such ratios stay the same over time; check that.

The original sources are Kaplan and Meier (1958) and [Cox (1972)](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x).

## The assumption that can break it

Censoring must be **unrelated to the risk**. If sick patients are the ones who stop attending, the survivors look healthier than they are, and no formula repairs that.

## Choosing

| Question | Use |
| --- | --- |
| will it happen within 90 days, and every record has 90 days of history? | an ordinary classifier |
| when will it happen, with many still waiting | survival analysis |
| several different ways it can end | competing-risks methods |

## Practise

<details><summary>Why is dropping censored customers biased?</summary>
Long-lived customers are the most likely to be still there, so the ones who remain in the data are the short-lived ones.
</details>

<details><summary>What does the curve's value of 0.7 at month 6 mean?</summary>
An estimated 70% have not yet had the event by month 6.
</details>

## Key terms

* **Censoring:** knowing only that the event had not happened by the last time you looked.
* **Hazard:** the risk of the event at a moment, among those still without it.
