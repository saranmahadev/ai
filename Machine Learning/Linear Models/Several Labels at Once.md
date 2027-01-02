A film can be a comedy **and** a love story **and** set in space. Softmax would force you to pick one. When several labels can be true together, you need a different output and a different way of scoring.

**You need:** [[Softmax Regression]] and [[Measuring Performance]].

## Not a competition

Softmax shares out a probability of 1 among the classes. If comedy goes up, romance must come down. That is right for "which animal is this?" and wrong here.

The simple answer: ask one yes-or-no question **per label**. Each gets its own [[Logistic Regression as a Classifier|logistic regression]], and its own probability. They need not add up to 1. All may be high, and all may be low.

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
rng = np.random.default_rng(0)
n = 3000
funny, love, space = rng.random(n) < 0.5, rng.random(n) < 0.4, rng.random(n) < 0.05
sad = ~funny & (rng.random(n) < 0.6)                          # a comedy is never sad
Y = np.column_stack([funny, love, space, sad]).astype(int)
X = Y @ rng.normal(size=(4, 12)) * 1.2 + rng.normal(0, 1.3, (n, 12))
names = ["funny", "love", "space", "sad"]

P = np.column_stack([LogisticRegression().fit(X[:2000], Y[:2000, j]).predict_proba(X[2000:])[:, 1] for j in range(4)])
true = Y[2000:]
print("one film:", dict(zip(names, P[1].round(2).tolist())), "  sum", P[1].sum().round(2))
```

```output
one film: {'funny': 0.99, 'love': 0.08, 'space': 0.0, 'sad': 0.02}   sum 1.1
```

## How good is it?

There is no single "accuracy" any more, and the choice matters:

```python
pred = (P > 0.5).astype(int)
print("every label right:       ", round((pred == true).all(1).mean(), 3))
print("single yes/no right:     ", round((pred == true).mean(), 3))
print("always answering no:     ", round((true == 0).mean(), 3))
for j, name in enumerate(names):
    tp = (pred[:, j] & true[:, j]).sum()
    print(f"  {name:6} precision {tp / max(pred[:, j].sum(), 1):.2f}  recall {tp / true[:, j].sum():.2f}  ({true[:, j].sum()} films)")
```

```output
every label right:        0.831
single yes/no right:      0.952
always answering no:      0.686
  funny  precision 0.95  recall 0.95  (519 films)
  love   precision 0.97  recall 0.96  (394 films)
  space  precision 0.83  recall 0.65  (52 films)
  sad    precision 0.88  recall 0.80  (290 films)
```

* **Every label right** is strict. One slip in four spoils the film.
* **Single answers right** flatters. With 500 possible labels and three true ones, a model that always says no is right 99% of the time.
* So report precision and recall. Average them **per label**, if rare labels matter as much as common ones, or over **all answers together**, if it's the volume that counts.

Look at *space*: rare, and found less often than the others. One threshold of 0.5 for all labels is hardly ever best. Choose one for each label on validation data.

## Labels that know each other

Here a comedy is never sad. Separate questions don't know that, and can answer yes to both:

```python
print("predicted funny and sad at once:", int((pred[:, 0] & pred[:, 3]).sum()), " in the data:", int((Y[:, 0] & Y[:, 3]).sum()))

chain_in = np.column_stack([X, Y[:, 0]])                        # also show the model whether it is funny
m = LogisticRegression().fit(chain_in[:2000], Y[:2000, 3])
sad_chain = m.predict(np.column_stack([X[2000:], pred[:, 0]]))  # when used, it sees the guess
print("with a chain:                   ", int((pred[:, 0] & sad_chain).sum()),
      f"  'sad' right {(pred[:, 3] == true[:, 3]).mean():.3f} → {(sad_chain == true[:, 3]).mean():.3f}")
```

```output
predicted funny and sad at once: 9  in the data: 0
with a chain:                    0   'sad' right 0.909 → 0.917
```

A **chain** asks the questions one after another, and shows each the earlier answers. Contradictions vanish. The danger is that an early mistake is passed on.

## In a neural network

Use one output per label, a sigmoid on each, and add up the losses ("binary cross-entropy"). All labels share the inner layers. So a rare label profits from what was learned for the common ones. That is the usual choice for tagging pictures or texts.

## Traps

* **Missing is not no.** In many datasets, people ticked what they noticed. An unticked label may just have been overlooked. Training takes it as a firm no.
* **Splitting the data.** With rare labels, a random split may leave none of them in the test set. Check the counts.
* **Is it really several labels?** If exactly one is true, use softmax. It makes use of that knowledge.

## Practise

<details><summary>A model gives a picture 0.9 for "dog" and 0.8 for "outdoors". Is something wrong, since that is more than 1?</summary>
No. They are answers to two questions, and both can be true.
</details>

<details><summary>You have 1,000 possible tags and a model with 99.7% of single answers right. Impressed?</summary>
No. If each item has three tags, saying no to everything gives 99.7%.
</details>

## Key terms

* **Multi-label classification:** each example may have any number of labels.
* **Subset accuracy:** the share of examples with every label right.
* **Classifier chain:** predicting labels in turn, each with the earlier ones as input.
