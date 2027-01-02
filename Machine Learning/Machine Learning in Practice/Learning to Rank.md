A search finds 3,000 pages. You show ten. Whether a page's score is 0.7 or 0.8 interests nobody. What counts is which one comes **first**. Training a model to get the **order** right is a task of its own.

**You need:** [[Logistic Regression as a Classifier]] and [[ROC and AUC]].

## Scores that don't matter

You could predict for each page whether it's relevant, and sort. That is fine to begin with. But such a model spends its effort on the wrong thing. It tries hard to get the 2,900th page right, and to decide whether a query is easy or hard in general. Neither changes the order within one search.

So learn from **pairs**. For one and the same query, page A is better than page B. The model gives both a score, and only the **difference** is judged:

$$P(A \text{ above } B) = \frac{1}{1 + e^{-(s_A - s_B)}}$$

This is logistic regression on the difference of the features. What the query does to all its pages alike cancels out.

```python
import numpy as np
from sklearn.linear_model import LinearRegression, LogisticRegression
rng = np.random.default_rng(0)
Q, D = 400, 20
words = rng.normal(0, 1, (Q, D)); fresh = rng.normal(0, 1, (Q, D))
busy = rng.normal(0, 3, (Q, 1))                                   # some topics are clicked a lot, whatever the page
words = words + 0.6 * busy                                        # and in those topics the word score is high for all pages
quality = (words - 0.6 * busy) + 1.0 * fresh + rng.normal(0, 0.5, (Q, D))
label = quality - 2.0 * busy                                      # what we observe: mixed up with the topic
X = np.stack([words, fresh], -1)

point = LinearRegression().fit(X[:300].reshape(-1, 2), label[:300].ravel())
i, j = rng.integers(0, D, (2, 300, 60))
q = np.arange(300)[:, None]
diff = (X[q, i] - X[q, j]).reshape(-1, 2); better = (label[q, i] > label[q, j]).ravel()
ok = (i != j).ravel()
pair = LogisticRegression(fit_intercept=False).fit(diff[ok], better[ok])

def top3(w):                                                       # how many of the true best 3 are shown in the first 3
    s = X[300:] @ w
    return np.mean([len(set(np.argsort(-a)[:3]) & set(np.argsort(-b)[:3])) / 3 for a, b in zip(s, quality[300:])])
print(f"predict each page alone: weights {point.coef_.round(2)}  best three found {top3(point.coef_):.0%}")
print(f"learn from pairs:        weights {pair.coef_[0].round(2)}  best three found {top3(pair.coef_[0]):.0%}")
```

```output
predict each page alone: weights [-2.2   0.97]  best three found 4%
learn from pairs:        weights [2.46 2.45]  best three found 76%
```

Look at the first weight. Judged page by page, matching words seem to **hurt**, since busy topics confuse the picture. Compared within a query, they help, and the order comes out right.

## The top counts most

Swapping places 1 and 2 matters. Swapping places 48 and 49 doesn't. A measure such as NDCG weighs each place by how likely it is to be looked at (the [[RAG]] course has the details).

You can't train on it directly. It changes only in jumps, when two pages swap. **LambdaMART** uses a trick: train on pairs, and give each pair a weight, equal to how much the measure would change if the two were swapped. So a mistake at the top pulls hard, and one at the bottom hardly at all. With boosted trees beneath, this has been a standard for many years. In LightGBM it's `objective="lambdarank"`. For an overview see [Liu (2009)](https://doi.org/10.1561/1500000016).

## Labels that lie

Where do the labels come from? Often from clicks. But people click on what's **at the top**, because it is at the top. Train on raw clicks, and the model learns to repeat the order you already had.

* Swap results at random for a small share of searches, and see how much a place by itself is worth.
* Then count a click at place 8 for more than one at place 1.
* "Looked at 1 and 2, clicked on 3" is a cleaner sign: 3 was better than 1 and 2.

## Practical notes

* **Split by query.** All pages of one query go into the same part. Otherwise the test is too easy.
* **Two stages.** A cheap method picks some hundred candidates out of millions. The learned ranker orders only those.
* **Beyond relevance.** Ten nearly equal results are a poor page, even if each is good. Variety has to be added on top.

It isn't only for search: products, job adverts, messages in an inbox, or the next patient to call in.

## Practise

<details><summary>Two models give the same order, but one has much better calibrated scores. Which ranks better?</summary>
Neither. The order is all that counts here.
</details>

<details><summary>Why are pairs only formed within one query?</summary>
Users never choose between pages from different searches, and comparing them would bring back what the topic mixes in.
</details>

## Key terms

* **Pairwise learning:** training on which of two items should come first.
* **Position bias:** items get clicked because of where they stand.
* **LambdaMART:** boosted trees trained on pairs, weighted by their effect on the ranking measure.
