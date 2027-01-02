"Your loan was refused. The most important factor was your income." True, and useless. What you want to know is: **what would have to change** for the answer to be yes? "With 4,000 more income a year, or one card less, it would have been granted." That you can check, dispute, or act on.

**You need:** [[Interpreting Models]] and [[Logistic Regression as a Classifier]].

## The nearest yes

Take the refused case. Look for a case that is as **similar** as possible, and for which the model says yes. The difference between the two is the explanation.

No one needs to understand the inside of the model for this. You only ask it about other cases. That is why Wachter and others ([2017](https://arxiv.org/abs/1711.00399)) proposed it for decisions about people: it explains without opening the box.

```python
import numpy as np
from sklearn.ensemble import RandomForestClassifier
rng = np.random.default_rng(0)
n = 4000
income, cards, years, age = rng.normal(35, 10, n), rng.integers(0, 7, n), rng.uniform(0, 15, n), rng.integers(20, 70, n)
good = (0.15 * income - 0.7 * cards + 0.15 * years + rng.normal(0, 1, n)) > 4.0
X = np.column_stack([income, cards, years, age])
model = RandomForestClassifier(100, min_samples_leaf=10, random_state=0, n_jobs=1).fit(X, good)

person = np.array([31.0, 3, 4.0, 45])
print(f"chance of a good loan: {model.predict_proba([person])[0, 1]:.2f} → refused\n")

spread = X.std(0)
tries = np.array([person + [i, -c, y, 0] for i in range(0, 21) for c in range(0, 4) for y in range(0, 6)])
yes = tries[model.predict_proba(tries)[:, 1] >= 0.5]
change = np.abs(yes - person) / spread                            # measured in typical spreads
order = np.argsort(change.sum(1) + 0.5 * (change > 0).sum(1))      # small changes, and few of them
shown = set()
for i in order:
    which = tuple(np.flatnonzero(change[i]))
    if which in shown:
        continue
    shown.add(which)
    d = yes[i] - person
    parts = [f"{v:+.0f} {u}" for v, u in zip(d, ["thousand income", "cards", "years at the bank"]) if v]
    print("yes with", " and ".join(parts))
    if len(shown) == 3:
        break
```

```output
chance of a good loan: 0.16 → refused

yes with +5 thousand income
yes with +3 years at the bank
yes with -2 cards
```

Each line is a different way to a yes. Give people **several**. What's easy for one is impossible for another.

## What makes a good one

* **Close.** "If you were a millionaire" is true and no help.
* **Few changes.** Nobody can act on eleven at once.
* **Possible.** You can't get younger, or change where you were born. Hold such things fixed. In the code, age is never touched.
* **Likely.** "Same job, three times the salary" may fool the model, and no such person exists. Stay near real cases.

## What it reveals about the model

Now let the search change what it **shouldn't** matter to change. Suppose the nearest yes for a woman is the same application with "man" in the box. You have found something that no list of important features would have shown so plainly. Testers use this systematically: change one thing that must not matter, and see if the answer moves.

## What it doesn't say

It explains the **model**, and not the world. "Close two cards, and the model says yes" doesn't mean that closing cards makes you a safer borrower. If the model has picked up a mere coincidence, the advice follows the coincidence. And if everybody follows it, the pattern may break.

The advice can also expire. If someone saves for a year, and meanwhile the model is replaced, the promise is worthless. Who gives such advice should be ready to stand by it.

## Practise

<details><summary>Why are the changes divided by the typical spread?</summary>
Otherwise one year counts as much as one thousand of income or one card. Dividing makes them comparable.
</details>

<details><summary>The nearest yes changes only the postcode. What do you do?</summary>
Look into it at once. A postcode often stands for origin or wealth, and the model may be treating people unfairly.
</details>

## Key terms

* **Counterfactual explanation:** the smallest change to a case that would have changed the decision.
* **Recourse:** a change that the person can really make.
