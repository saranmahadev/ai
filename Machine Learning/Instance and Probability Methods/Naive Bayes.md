**Naive Bayes** asks, for each class, how likely it is to produce these features, and combines that with how common the class is. The "naive" step assumes features are independent within a class.

**You need:** [[Bayes Theorem]], [[Independence]] and [[Conditional Probability]].

## The detective picture

Start with how common each explanation is. Each clue then multiplies the odds by how much more likely it is under one explanation than the other. Independence means treating every clue as new information.

## The formula

$$P(c \mid x_1,\dots,x_d) \propto P(c)\prod_{j} P(x_j \mid c)$$

It turns one impossible estimate, the probability of a whole combination of features, into many easy ones.

## Odds form

Each word multiplies the odds by a likelihood ratio.

```python
odds = 0.4 / 0.6
ratios = {"free": 0.60 / 0.05, "urgent": 0.35 / 0.10, "meeting": 0.05 / 0.40}
for word, r in ratios.items():
    odds *= r
    print(f"after {word:8} odds {odds:6.2f}  P(spam) {odds / (1 + odds):.3f}")
```

```output
after free     odds   8.00  P(spam) 0.889
after urgent   odds  28.00  P(spam) 0.966
after meeting  odds   3.50  P(spam) 0.778
```

## Numbers as features

For continuous features, assume a normal distribution in each class (**Gaussian** naive Bayes). Training is just computing means and spreads.

```python
import numpy as np
rng = np.random.default_rng(0)
y = rng.integers(0, 2, 1000)
X = rng.normal(np.where(y[:, None] == 1, [2.0, 1.0], [0.0, 0.0]), 1.0)

def fit(X, y):
    return [(X[y == c].mean(axis=0), X[y == c].std(axis=0), np.mean(y == c)) for c in (0, 1)]

def predict(model, X):
    scores = [np.log(prior) - np.sum(np.log(sd) + 0.5 * ((X - mu) / sd) ** 2, axis=1) for mu, sd, prior in model]
    return np.argmax(scores, axis=0)

model = fit(X, y)
print("accuracy", np.mean(predict(model, X) == y).round(3))
print("class 1 means", model[1][0].round(2))
```

```output
accuracy 0.864
class 1 means [2.   0.98]
```

Logarithms turn the product into a sum and avoid underflow.

## Reading the odds

"free" takes the odds to 8, "urgent" to 28, and "meeting" cuts them back to 3.5, which is a probability of 0.778. Each word acts separately, so you can see exactly which pushed the decision.

## When independence fails

Feed it the same feature twice and it counts the evidence twice.

```python
def posterior(copies, ratio=3.0):
    odds = ratio ** copies
    return odds / (1 + odds)
print([round(posterior(c), 3) for c in (1, 2, 5)])
```

```output
[0.75, 0.9, 0.996]
```

The **ranking** of classes often survives this; the probabilities become overconfident. It remains a fast, strong baseline for text.

## Practise

<details><summary>Why add logarithms instead of multiplying probabilities?</summary>
Long products underflow to zero.
</details>

## Key terms

* **Prior:** the class probability before seeing features.
* **Likelihood ratio:** how much a feature favours one class.
