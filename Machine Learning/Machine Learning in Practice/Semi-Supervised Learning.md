You have 40 labelled pictures and 1,200 without labels. The unlabelled ones cost nothing and still show what the data **looks like**. Semi-supervised learning uses them, and sometimes it backfires.

**You need:** [[Labelling Data]] and [[k-Nearest Neighbours]].

## How can unlabelled data help?

Imagine two clouds of points, with one labelled point in each. With only those two you would draw a boundary half way between them. See all the points and you would draw it through the **gap** between the clouds, a far better place.

That works if one thing is true: **points close together, or joined by a chain of close points, usually share a label.** Every method here relies on it in some form. Where it is false, the extra data misleads.

## Two ways to use it

**Self-training.** Train on the labelled few. Let the model label the rest, keep the answers it is sure of, train again, and repeat.

**Label spreading.** Connect each point to its nearest neighbours, and let the known labels flow along the connections.

Here are both, on handwritten digits:

```python
import warnings
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.semi_supervised import LabelSpreading

warnings.filterwarnings("ignore")                                # label spreading divides 0 by 0 for points far from any label
X, y = load_digits(return_X_y=True)
order = np.random.default_rng(0).permutation(len(y))
X, y = X[order] / 16, y[order]
X, test, y, y_test = X[:1200], X[1200:], y[:1200], y[1200:]

fit = lambda data, labels: LogisticRegression(max_iter=2000).fit(data, labels)
print("labels   labels only   self-training (wrong labels)   spreading")
for n in (20, 40, 80, 200):
    model = first = fit(X[:n], y[:n])
    for _ in range(6):
        p = model.predict_proba(X)
        labels, keep = p.argmax(1), p.max(1) > 0.8                # its own answers, where it is sure
        labels[:n], keep[:n] = y[:n], True                        # the real labels always stay
        model = fit(X[keep], labels[keep])
    wrong = np.mean(labels[keep] != y[keep])
    spread = LabelSpreading(kernel="knn", n_neighbors=7).fit(X, np.r_[y[:n], [-1] * (1200 - n)])
    print(f"{n:6}   {first.score(test, y_test):11.0%}   {model.score(test, y_test):13.0%} {f'({wrong:.0%})':>14}   {spread.score(test, y_test):9.0%}")
```

```output
labels   labels only   self-training (wrong labels)   spreading
    20           60%             34%          (55%)         69%
    40           76%             57%          (13%)         89%
    80           90%             87%           (2%)         93%
   200           93%             93%           (1%)         96%
```

## Two opposite stories

**Label spreading** helps most when labels are few: with 40, it goes from 76% to 89%, as good as 80 labels would have given. Digits suit it, since a 7 resembles other 7s.

**Self-training** made things much **worse** at 20 and 40 labels. Look at the share of wrong labels: with 20, more than half of what the model taught itself was false. It had seen some digits only once, was sure of answers it should not have been sure of, and then learned from those answers and became surer still. Nobody corrected it, because nobody was there.

Only at 200 labels, when the first model is already good, does self-training do no harm, and then there is little left to gain.

## Using it safely

* **Keep a labelled test set** and compare with using the labels alone. Without that comparison you cannot see the first disaster above. Nothing in the training looks wrong.
* **Check that confidence means something.** "80% sure" from a poor model is not 80% ([[Probability Calibration]]).
* **Make sure the unlabelled data is of the same kind.** Unlabelled photographs full of animals you have no label for will be forced into the labels you have.
* **Consider spending the effort on labels.** Going from 40 to 80 real labels gained 14 points here. An hour of labelling is often the better method.

## The large version

Today's most successful use of unlabelled data skips the labels altogether: first learn from the data itself, for example by predicting hidden parts, and then adjust with a few labels. Language models and image models are built that way. If a pretrained model exists for your kind of data, start from it before trying anything on this page.

Self-training survives there as well, in a careful form. [FixMatch](https://arxiv.org/abs/2001.07685) (2020) accepts a model's own label only when it is very sure, and then asks for the same answer on a heavily distorted copy of the picture.

## Practise

<details><summary>Why is a model's confidence not enough to trust its own labels?</summary>
A model trained on very little can be confidently wrong, and training on those answers makes the same errors stronger.
</details>

<details><summary>For which problem would label spreading fail: sorting photos of leaves by species, or deciding whether a number is odd?</summary>
Odd numbers. 6 and 7 are neighbours with different labels, so nearness says nothing about the answer.
</details>

## Key terms

* **Semi-supervised learning:** learning from a few labelled and many unlabelled examples.
* **Pseudo-label:** a label produced by the model itself.
