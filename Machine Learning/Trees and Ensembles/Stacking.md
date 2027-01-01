Three models disagree about a case. Voting treats them as equals. **Stacking** trains a further small model to learn **whom to believe**.

**You need:** [[Random Forests]], [[Gradient Boosting]] and [[Train, Validation and Test Sets]].

## Different from bagging and boosting

A random forest averages many copies of one kind of model. Boosting builds models that repair each other. Stacking combines models that are **different in kind**, such as a linear model, a neighbour search and a tree, because different kinds make different mistakes.

Each base model predicts. Those predictions become the **features** for a second, simple model, usually logistic regression, which gives the final answer.

## The trap

The obvious recipe is: train the base models, have them predict the training data, train the second model on that. Try it, next to the correct way:

```python
import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict, train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

X, y = make_classification(3000, 20, n_informative=8, n_redundant=4, n_clusters_per_class=4, flip_y=0.05, random_state=3)
A, B, ya, yb = train_test_split(X, y, test_size=0.5, random_state=0)
models = {"linear": make_pipeline(StandardScaler(), LogisticRegression()),
          "neighbours": make_pipeline(StandardScaler(), KNeighborsClassifier(7)),
          "tree": DecisionTreeClassifier(random_state=0),
          "naive Bayes": GaussianNB()}
for name, m in models.items():
    m.fit(A, ya)
    print(f"{name:12} training {m.score(A, ya):.3f}   test {m.score(B, yb):.3f}")

column = lambda m, data: m.predict_proba(data)[:, 1]
test = np.column_stack([column(m, B) for m in models.values()])
seen = np.column_stack([column(m, A) for m in models.values()])            # predictions on data they trained on
unseen = np.column_stack([cross_val_predict(m, A, ya, cv=5, method="predict_proba")[:, 1] for m in models.values()])

print(f"\naverage of the four        {np.mean((test.mean(1) > 0.5) == yb):.3f}")
for name, features in (("stacked, trained on seen  ", seen), ("stacked, trained on unseen", unseen)):
    top = LogisticRegression().fit(features, ya)
    print(f"{name} {top.score(test, yb):.3f}   trust: " + ", ".join(f"{n} {w:.1f}" for n, w in zip(models, top.coef_[0])))
```

```output
linear       training 0.711   test 0.704
neighbours   training 0.878   test 0.828
tree         training 1.000   test 0.764
naive Bayes  training 0.735   test 0.711

average of the four        0.808
stacked, trained on seen   0.764   trust: linear 0.4, neighbours 2.0, tree 8.0, naive Bayes 0.6
stacked, trained on unseen 0.842   trust: linear 1.3, neighbours 4.8, tree 0.9, naive Bayes 0.1
```

Look at the trust in the two stacked rows. On its own training data the tree is right **100%** of the time, because it has memorised it. The second model sees a colleague who never errs and gives the tree nearly all its trust. On new data the tree is mediocre, and the whole stack scores exactly as badly as the tree.

In the last row, each prediction was made by a copy of the model that had **not** seen that example (`cross_val_predict` arranges this by [[Cross-Validation|splitting the data into fifths]]). Now the second model sees how the others really behave. It trusts the neighbours most, listens a little to the rest, and beats them all.

The rule is the same as everywhere in this course: **judge on data that was not used for learning.** Here it applies between the two layers as well.

## Is it worth it?

The gain over the best single model was about one point. That is typical. It pays in a competition, or where one point means lives or a lot of money. The costs: several models to train, serve, monitor and explain, and a system as slow as its slowest member.

Before stacking, try these in order: better features, a tuned [[Gradient Boosting|boosted tree]], a plain average of two good models. An average needs no second layer and cannot overfit.

## What makes a good stack

* **Variety beats strength.** Five nearly identical boosted trees add little. A weak model that errs on *different* cases can add a lot.
* **Keep the top simple.** It has only a handful of inputs. A complex one will overfit them.
* **Give it probabilities, not votes.** "51% sure" and "99% sure" should not count the same.

The idea is from Wolpert, [1992](https://doi.org/10.1016/S0893-6080(05)80023-1).

## Practise

<details><summary>A stack scores 0.99 in training and 0.80 on test data, worse than its best member. What do you check first?</summary>
Whether the second model was trained on predictions the base models made for their own training data.
</details>

<details><summary>Two base models always give the same answer. Is there any point in keeping both?</summary>
No. The second adds cost and no information.
</details>

## Key terms

* **Stacking:** training a model on the predictions of other models.
* **Out-of-fold prediction:** a prediction for an example, made by a model that did not train on it.
