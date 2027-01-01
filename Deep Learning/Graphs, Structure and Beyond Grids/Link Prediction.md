Who will become friends? Which drug might act on which protein? Given a network of known links, **link prediction** estimates which missing ones are likely to exist.

**You need:** [[Graph Neural Networks]] and [[ROC and AUC]].

## Friends of friends

Before any learning, try the obvious: two people with many friends in common probably know each other, or soon will. Count the **common neighbours**.

One refinement matters. Sharing a friend who knows everybody means little. Sharing one who knows only four people means a lot. So let each common friend count less the more friends they have. That is the **Adamic–Adar** score, and it is a strong baseline thirty lines shorter than any network.

## Learning a position for each node

Both of those need a common friend. Two people in the same circle who share none yet get zero.

A learned method gives each node a short list of numbers, an **embedding**, such that linked nodes get similar lists. Then any two nodes can be compared, connected or not. The simplest way to get one is to break the table of links into its main patterns with an SVD. Graph neural networks go further and can use what is known **about** each node too.

## Hide some links and try to find them

Five circles of 30 people, mostly linked within their circle. A tenth of the links are hidden. Each method must score the hidden links above pairs that are really unlinked.

```python
import numpy as np
from sklearn.metrics import roc_auc_score
r = np.random.default_rng(0)
circle = np.repeat(np.arange(5), 30)
chance = np.where(circle[:, None] == circle[None], 0.25, 0.01)
true = np.triu(r.random((150, 150)) < chance, 1)

links = np.argwhere(true)
r.shuffle(links)
hidden = links[: len(links) // 10]
A = true.copy()
A[hidden[:, 0], hidden[:, 1]] = False                                   # the methods never see these
A = (A | A.T).astype(float)

degree = A.sum(1)
rarity = np.where(degree > 1, 1 / np.log(np.maximum(degree, 2)), 0)
U, s, V = np.linalg.svd(A)
scores = {"popularity of both": np.outer(degree, degree), "common neighbours": A @ A,
          "Adamic-Adar": A @ np.diag(rarity) @ A, "embedding (SVD, 5)": (U[:, :5] * s[:5]) @ V[:5]}

unlinked = np.argwhere(np.triu(~true, 1))
easy = unlinked[r.choice(len(unlinked), 2000, replace=False)]           # any two unlinked people
inside = unlinked[circle[unlinked[:, 0]] == circle[unlinked[:, 1]]]     # unlinked, but in the same circle

def auc(S, wrong):
    pairs = np.r_[hidden, wrong]
    return roc_auc_score([1] * len(hidden) + [0] * len(wrong), S[pairs[:, 0], pairs[:, 1]])

print(f"{'':20} against random pairs   against pairs in one circle")
for name, S in scores.items():
    print(f"{name:20} {auc(S, easy):15.2f} {auc(S, inside):26.2f}")
```

```output
                     against random pairs   against pairs in one circle
popularity of both              0.43                       0.46
common neighbours               0.74                       0.46
Adamic-Adar                     0.74                       0.48
embedding (SVD, 5)              0.82                       0.38
```

(0.5 is guessing, 1 is perfect.) In the first column there is a clear order: the embedding wins, and popularity is worthless here.

Now the second column. The same methods, asked to tell real links from unlinked pairs **within** one circle, do no better than guessing. They had learned who belongs to which circle, and nothing finer. In this made-up world there *is* nothing finer, since links inside a circle are random.

## The test decides the score

That is the most important lesson here. Most pairs in a large network are so obviously unconnected that rejecting them is trivial, and a score of 0.95 may mean only that. Published results have been inflated this way.

Choose the wrong pairs to match the use. A "people you may know" list chooses among people **near** you, so test on those. And measure what the user sees: of the ten suggested, how many were right?

Two more traps:

* **Leaking the answer.** The hidden link must be removed before computing features or training. Leave it in, and its two ends count as neighbours of each other.
* **Time.** In real life you predict future links from past ones. Hide the **newest** links, not random ones.

## Where it is used

Suggesting contacts and products, completing knowledge graphs ("Paris – capital of – ?"), and proposing drugs to test. In the last case a ranked list is valuable even if most of it is wrong, because testing twenty candidates instead of twenty thousand is the whole gain.

It also shapes what it predicts. Suggest friends of friends and people befriend them, circles close up, and the model looks better and better. Mix in some suggestions from further away.

Liben-Nowell and Kleinberg's [study](https://doi.org/10.1002/asi.20591) (2007) set the problem out, and [SEAL](https://arxiv.org/abs/1802.09691) (2018) is a good example of graph networks applied to it.

## Practise

<details><summary>Two people share one friend, who has 5,000 contacts. Is that strong evidence?</summary>
Weak. Adamic–Adar would divide by log 5,000. A shared friend with three contacts says far more.
</details>

<details><summary>A model scores 0.97 on random pairs, and users say the suggestions are poor. Why?</summary>
Random pairs are easy to reject. Among the plausible candidates that users actually see, it may be no better than chance.
</details>

## Key terms

* **Link prediction:** estimating which missing links exist or will appear.
* **Hard negatives:** wrong candidates that are difficult to tell from right ones.
