A model learns what its data shows. Where the data underrepresents people, records past prejudice or measures the wrong thing, the model repeats it.

**You need:** [[Datasets, Features and Labels]], [[Sampling and Bias]] and [[Train, Validation and Test Sets]].

## Where it enters

| Source | Example |
| --- | --- |
| sampling | a group barely present in training |
| history | past decisions used as labels |
| measurement | a proxy standing in for the real quantity |
| deployment | used on people it was not built for |

## A minority in the average

Two groups follow different rules. One model is fitted to all.

```python
import numpy as np
rng = np.random.default_rng(0)
def data(n, group):
    X = rng.normal(size=(n, 2))
    w = np.array([1.0, 1.0]) if group == 0 else np.array([1.0, -1.0])
    return X, (X @ w > 0).astype(float)

for share in (0.5, 0.1, 0.02):
    nb = int(2000 * share)
    (Xa, ya), (Xb, yb) = data(2000 - nb, 0), data(nb, 1)
    X, y = np.vstack([Xa, Xb]), np.r_[ya, yb]
    w = np.linalg.lstsq(np.c_[np.ones(len(X)), X], y - 0.5, rcond=None)[0]
    acc = []
    for g in (0, 1):
        T, t = data(20_000, g)
        acc.append(np.mean((np.c_[np.ones(len(T)), T] @ w > 0) == t))
    print(f"group B share {share:4}: accuracy A {acc[0]:.2f}  B {acc[1]:.2f}")
```

```output
group B share  0.5: accuracy A 0.74  B 0.76
group B share  0.1: accuracy A 0.97  B 0.54
group B share 0.02: accuracy A 0.99  B 0.51
```

The overall accuracy looks fine while group B's is that of a coin. **Report results by group.**

```bench
id: group-share
title: Who is in the training data?
fallback: Change a group's share of the data and watch its error.
```

## Reading the shares

With equal shares the single model is equally mediocre for both groups, about 0.75. As group B shrinks to 2%, group A gets 0.99 and group B 0.51. The model did exactly what it was asked: minimise the average, and B barely counts in it.

## Three documented cases

* **Face analysis.** *Gender Shades* (Buolamwini and Gebru, [2018](https://proceedings.mlr.press/v81/buolamwini18a.html)) measured commercial gender classifiers: error up to 34.7% for darker-skinned women and 0.8% for lighter-skinned men.
* **Health care.** An algorithm used **cost** of care as a proxy for **need**. Because less had been spent on Black patients with the same illness, they scored as healthier (Obermeyer and others, [2019](https://doi.org/10.1126/science.aax2342)).
* **Hiring.** Reuters reported in 2018 that Amazon dropped an experimental résumé screener that had learned from mostly male applications to penalise words associated with women.

## What helps

Collect data that covers who the model will meet; question what the label really measures; evaluate by group and by combinations of groups; write down where the data came from. Removing the sensitive column is not enough, since other columns reveal it.

## Practise

<details><summary>Why can "arrest" be a biased label for "crime"?</summary>
It also reflects where and whom police choose to check.
</details>

## Key terms

* **Proxy:** a measurable stand-in for what you actually want.
