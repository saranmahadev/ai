Your phone unlocks when it sees your face. The network in it was never trained on you. It was finished long before you bought the phone. So it can't have a class called "you". It must have learned something more general: to tell whether two pictures show **the same person**.

**You need:** [[Cosine Similarity]] and [[Loss Functions for Deep Networks]].

## Distances, not classes

A classifier has one output for each class, and the list is fixed. Add a colleague, and you would have to train again.

So let the network turn a face into a **vector**, such as 512 numbers, and train it so that distances mean something: small for two pictures of one person, large for two people. To register you, the phone stores one vector. To recognise you, it measures one distance. This is called **metric learning**.

One way of training takes three pictures at a time: an anchor, another picture of the same person, and one of somebody else. The stranger must be further away than the friend, by a margin m:

$$L = \max\big(0,\; d(\text{anchor}, \text{same}) - d(\text{anchor}, \text{other}) + m\big)$$

This **triplet loss** is zero once the order is right ([FaceNet, 2015](https://arxiv.org/abs/1503.03832)).

Here are handwritten digits in place of faces. As with faces, the light falls differently on every picture: from the left, from above, strong or weak. The map is trained on 0 to 6, and then tested on **7, 8 and 9, which it has never seen**.

```python
import numpy as np
from sklearn.datasets import load_digits
from sklearn.metrics import roc_auc_score
X, y = load_digits(return_X_y=True); X = X / 16
rng = np.random.default_rng(0)
row, col = np.repeat(np.linspace(-1, 1, 8), 8), np.tile(np.linspace(-1, 1, 8), 8)
X = X + rng.normal(0, 0.8, (len(X), 1)) * row + rng.normal(0, 0.8, (len(X), 1)) * col + rng.normal(0, 0.5, (len(X), 1))     # light
old, new = y <= 6, y >= 7
W = 0.5 * np.eye(64)                                       # to begin with, plain distance between pixels
Xo, yo = X[old], y[old]
for step in range(3000):
    a = rng.integers(0, len(Xo), 128)
    p = np.array([rng.choice(np.flatnonzero(yo == yo[i])) for i in a]); q = rng.integers(0, len(Xo), 128)
    dp, dq = (Xo[a] - Xo[p]), (Xo[a] - Xo[q])
    zp, zq = dp @ W, dq @ W
    active = ((zp ** 2).sum(1) - (zq ** 2).sum(1) + 1.0 > 0) & (yo[a] != yo[q])
    W -= 0.02 * (dp[active].T @ zp[active] - dq[active].T @ zq[active]) / 128

def same_or_not(Z, labels, pairs=20_000):
    i, j = rng.integers(0, len(Z), (2, pairs)); ok = i != j
    return roc_auc_score((labels[i] == labels[j])[ok], -np.linalg.norm(Z[i] - Z[j], axis=1)[ok])
print(f"same digit or not, for 7, 8 and 9:  raw pixels {same_or_not(X[new], y[new]):.3f}   learned distance {same_or_not(X[new] @ W, y[new]):.3f}")
```

```output
same digit or not, for 7, 8 and 9:  raw pixels 0.511   learned distance 0.756
```

The learned distance does much better, on digits it was never shown. It hasn't learned what a 7 is. It has learned what to **ignore**: two pictures can differ a great deal in light, and still show the same thing. That holds for strangers too.

## Which triplets?

After a short time, most random triplets are easy, and teach nothing. Look for **hard** ones: strangers who look alike. But the very hardest are often wrong labels. So take those of middling difficulty.

Today most systems train another way, as a classifier over a great many people, with a stricter rule: the right class must win even after its angle has been made worse on purpose ([ArcFace, 2018](https://arxiv.org/abs/1801.07698)). Afterwards the output layer is thrown away, and the vectors remain.

## One against one, or one against all

**"Is this Asha?"** is one comparison. **"Who is this?"** is a comparison with everybody in the database. And mistakes add up:

```python
false_match = 1e-5                                        # one in 100,000 strangers looks close enough
for people in (1, 1_000, 100_000, 10_000_000):
    print(f"{people:>10,} in the database: a stranger matches someone with probability {1 - (1 - false_match) ** people:.1%}")
```

```output
         1 in the database: a stranger matches someone with probability 0.0%
     1,000 in the database: a stranger matches someone with probability 1.0%
   100,000 in the database: a stranger matches someone with probability 63.2%
10,000,000 in the database: a stranger matches someone with probability 100.0%
```

A system that is superb at unlocking phones accuses innocent people when it's turned on a whole city. The **task** has changed, and not the network. People in several countries have been arrested on such a match alone.

## The questions beyond the technique

* **Not equally good for all.** Error rates have differed greatly between groups, depending on who was in the training pictures ([[Bias in Data]]).
* **A face can't be changed.** A stolen password is replaced in a minute.
* **Pictures and masks.** Phones check for depth or movement, so that a photograph doesn't pass.
* **The law.** Face data is specially protected in many places, and the EU largely forbids live recognition in public spaces by the police.

The technique itself is much wider: recognising signatures, whales by their fins, or the same product in two shops.

## Practise

<details><summary>Why can you add a new colleague without training?</summary>
The network only makes a vector. You store theirs, and compare.
</details>

<details><summary>The triplet loss is 0 for nearly all triplets. Is training finished?</summary>
No. The triplets are too easy. Choose strangers who look more alike.
</details>

## Key terms

* **Metric learning:** training a network so that distances between its vectors mean likeness.
* **Triplet loss:** the same must be nearer than the different, by a margin.
* **Verification and identification:** is it this person, against who is it.
