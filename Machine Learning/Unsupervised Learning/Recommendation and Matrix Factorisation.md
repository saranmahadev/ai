Users have rated a few items. Which unrated ones would they like? **Matrix factorisation** explains each rating with a short vector for the user and one for the item.

**You need:** [[k-Means Clustering]], [[Low-Rank Approximation and Matrix Factorisation]] and [[Gradient Descent]].

## Tastes and qualities

Suppose films differ in how much action and how much romance they have, and people differ in how much they like each. A rating is high when the two match. Factorisation discovers such traits from ratings alone, without names for them.

## The model

$$\hat r_{ui} = \mu + b_u + b_i + p_u\cdot q_i$$

μ is the average, b the tendencies of this user and item, and pᵤ·qᵢ the match between tastes and qualities. Fit by minimising squared error on the **observed** entries only, with a penalty.

## Fit it

100 users, 60 items, a fifth of the ratings known.

```python
import numpy as np
rng = np.random.default_rng(0)
true_p, true_q = rng.normal(size=(100, 2)), rng.normal(size=(60, 2))
R = 3.5 + true_p @ true_q.T * 0.8 + rng.normal(0, 0.3, (100, 60))
seen = rng.random(R.shape) < 0.2
users, items = np.nonzero(seen)
mu = R[seen].mean()

def fit(k, steps=60, rate=0.02, lam=0.1):
    r = np.random.default_rng(1)
    P, Q = r.normal(0, 0.1, (100, k)), r.normal(0, 0.1, (60, k))
    bu, bi = np.zeros(100), np.zeros(60)
    for _ in range(steps):
        for n in r.permutation(len(users)):
            u, i = users[n], items[n]
            e = R[u, i] - (mu + bu[u] + bi[i] + P[u] @ Q[i])
            bu[u] += rate * (e - lam * bu[u])
            bi[i] += rate * (e - lam * bi[i])
            P[u], Q[i] = P[u] + rate * (e * Q[i] - lam * P[u]), Q[i] + rate * (e * P[u] - lam * Q[i])
    pred = mu + bu[:, None] + bi[None] + P @ Q.T
    rmse = lambda m: np.sqrt(np.mean((R - pred)[m] ** 2))
    return rmse(seen), rmse(~seen)

print(f"predict the average: unseen RMSE {np.sqrt(np.mean((R[~seen] - mu) ** 2)):.2f}")
for k in (0, 2, 10):
    train, test = fit(k)
    print(f"{k:2} factors: seen {train:.2f}  unseen {test:.2f}")
```

```output
predict the average: unseen RMSE 1.24
 0 factors: seen 1.23  unseen 1.29
 2 factors: seen 0.28  unseen 0.48
10 factors: seen 0.25  unseen 0.56
```

With no factors the model knows only who rates high and what is popular, which is no help in this data, built purely from taste. Two factors, the true number, capture it; ten fit the seen ratings better and the unseen ones worse.

## Ranking and clicks

Clicks and purchases are **implicit** feedback: there are no true negatives, and what was shown shapes what was clicked. Measure the quality of the ranked list, not only rating error.

## Cold start

A new user or item has no vector. Use what is known about them (**content-based** methods) until ratings arrive.

## Care

Recommending what is already popular feeds itself. Systems tuned only for engagement can narrow what people see.

## Practise

<details><summary>Why fit only the observed entries?</summary>
A blank means unknown, not zero.
</details>

## Key terms

* **Collaborative filtering:** recommending from the behaviour of many users.
