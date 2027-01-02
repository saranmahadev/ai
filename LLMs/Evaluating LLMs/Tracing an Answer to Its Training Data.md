A model writes a strange sentence. Where did it get that? It read a few trillion words, and they have all dissolved into the same weights. Still, one can ask: **which training texts pushed it towards this answer**, and how hard?

**You need:** [[Causal Language Modeling as a Pretraining Objective]] and [[Gradient Descent]].

## The honest experiment

Take one text out. Train again from the beginning. Compare the answers. The difference is the influence of that text.

With a small model you can really do that. With a large one, each experiment would cost millions, for every single text. So one estimates.

## The estimate

Suppose we had given one example a **tiny** bit less weight. In which direction would the weights have moved? That can be calculated from two things: the slope of the loss for that example, and the curvature of the loss as a whole. Then ask what this small shift would do to the answer in question. Multiplied together, that is the **influence function**.

In words: two examples influence each other if they pull at the **same weights in the same direction**.

```python
import numpy as np
rng = np.random.default_rng(0)
n, d = 200, 5
X = rng.normal(size=(n, d)); y = X @ rng.normal(size=d) + rng.normal(0, 0.5, n)
X[7], y[7] = np.array([2.5, 0, 0, 0, 0]), 9.0                            # one wild example
question, lam = np.array([1.0, 0.2, 0, 0, 0]), 1.0

fit = lambda X, y: np.linalg.solve(X.T @ X + lam * np.eye(d), X.T @ y)
w = fit(X, y)
H = X.T @ X + lam * np.eye(d)                                            # curvature
estimate = (X @ w - y) * (X @ np.linalg.solve(H, question))              # change of the answer if example i were removed
truth = np.array([question @ (fit(np.delete(X, i, 0), np.delete(y, i)) - w) for i in range(n)])   # really train again, 200 times

print("estimate against retraining, correlation:", np.corrcoef(estimate, truth)[0, 1].round(3))
print("examples with the largest effect:", np.argsort(-np.abs(estimate))[:3].tolist(), "  (the wild one is number 7)")
print(f"number 7: estimated {estimate[7]:+.3f}, truly {truth[7]:+.3f}")
```

```output
estimate against retraining, correlation: 1.0
examples with the largest effect: [7, 54, 89]   (the wild one is number 7)
number 7: estimated -0.085, truly -0.089
```

One calculation stands in for 200 trainings. It finds the culprit at once. For the wild example, it underrates the effect a little, since taking it out is not a **tiny** change.

## With a large model

Curvature for billions of weights can't even be written down. Clever approximations made it possible for models with up to 52 billion weights ([Grosse and others, 2023](https://arxiv.org/abs/2308.03296)). What they found is worth more than the method:

* **Small models match words.** The most influential texts share phrases with the answer.
* **Large models match ideas.** For a question about a computer that doesn't want to be switched off, the top texts were stories about **survival**, without the same words. Sometimes they were in another language.
* **Influence is spread thin.** Usually no single text is behind an answer. It's many thousands, each a little.

So answers aren't copied from one source, as a rule. And where a single text does stand out, you may have found something learned by heart ([[Memorization and Training Data Leakage]]).

## Simpler ways

* **Search.** Does the answer, or a long piece of it, appear word for word in the training data? This needs access to the data and a good index, and is exact. Some projects with open data offer it live.
* **Similarity.** Which texts are closest in meaning? Quick, and misleading. Being **alike** isn't the same as having **caused** it.
* **Ask the model?** No. If it names a source, this is another piece of generated text. It has no memory of where things came from.

## What it's used for

* **Cleaning data.** Find the examples that do most damage on a test, and look at them. Often they're wrongly labelled.
* **Choosing data.** Which sources help with the task you care about?
* **Explaining odd behaviour,** and finding planted texts ([[Data Poisoning]]).
* **Paying authors.** If one could say what share each work had in an answer, money could follow. With influences spread so thin, and estimates so rough, no method is yet good enough to settle a bill.

## Be careful

For networks, the calculation rests on assumptions that don't quite hold: that training had finished, and that the surroundings are a simple bowl. Results change with the details. Test it in the only convincing way: take the top texts out, train a small model again, and see if the behaviour goes away.

## Practise

<details><summary>An example is fitted perfectly, with an error of 0. What is its influence?</summary>
By this estimate, 0. It doesn't pull at the weights any more, so taking it out changes nothing at first.
</details>

<details><summary>A chatbot says: "I know this from the New York Times." What is that worth?</summary>
Nothing as evidence. It has no record of its sources, and is completing a sentence in a likely way. It's different if it has just searched and gives you a link.
</details>

## Key terms

* **Influence function:** an estimate of how an answer would change if one training example had a little less weight.
* **Data attribution:** finding the training data behind a model's behaviour.
