"I'm 50% sure." That can mean two things. *It's a coin toss, and no one can know.* Or: *I've never seen anything like this.* The first calls for a shrug, the second for more data. A single number hides which one it is.

**You need:** [[Probability Calibration]] and [[Random Forests]].

## The dice and the stranger

* **Chance in the world.** You know the coin perfectly, and still can't say how it lands. More data doesn't help. This is called **aleatoric** uncertainty, from the Latin for dice.
* **Gaps in your knowledge.** You have been handed a strange coin and have tossed it twice. More tosses would help. This is **epistemic** uncertainty, from the Greek for knowledge.

The difference matters for what you do next:

| Mostly | Do |
| --- | --- |
| chance | accept it, plan for it, or measure something new about each case |
| ignorance | collect more examples of this kind, or hand the case to a person |

## Telling them apart

Ask several models that were trained on slightly different data. If they all say 50%, they **agree** that it's a toss-up. If half of them say 95% and half say 5%, they don't know, and their average of 50% is a different kind of 50%.

```python
import numpy as np
from sklearn.ensemble import RandomForestClassifier
rng = np.random.default_rng(0)

def make(n, low=-3, high=3):
    x = rng.uniform(low, high, n)
    p = np.where(x < 0, 0.5, np.where(x < 2, 0.95, 0.05))       # left: a coin toss. Right: clear rules
    return x[:, None], (rng.random(n) < p).astype(int)

X, y = make(3000)
keep = (X[:, 0] < 1.0) | (X[:, 0] > 2.8) | (rng.random(3000) < 0.01)     # hardly any examples between 1 and 2.8
X, y = X[keep], y[keep]

models = [RandomForestClassifier(20, min_samples_leaf=20, random_state=s, n_jobs=1).fit(X[i], y[i])
          for s in range(20) for i in [rng.integers(0, len(X), len(X))]]
H = lambda p: -(p * np.log2(np.clip(p, 1e-9, 1)) + (1 - p) * np.log2(np.clip(1 - p, 1e-9, 1)))

print("    x   average   total   chance   ignorance")
for v in (-1.5, 0.5, 2.0):
    p = np.array([m.predict_proba([[v]])[0, 1] for m in models])
    total, chance = H(p.mean()), H(p).mean()
    print(f"{v:5}   {p.mean():7.2f} {total:7.2f} {chance:8.2f} {total - chance:11.2f}")
```

```output
    x   average   total   chance   ignorance
 -1.5      0.66    0.93     0.89        0.04
  0.5      0.97    0.19     0.17        0.02
  2.0      0.43    0.98     0.62        0.36
```

## Reading the table

The total is the [[Entropy]] of the average prediction: 1 bit for a toss-up, 0 for certainty. The **chance** part is the average of each model's own doubt. What is left over comes from the models **disagreeing**, and that is the ignorance.

* At −1.5 nearly everything is chance. All the models agree that no one can know.
* At 0.5 both are small. It's clear, and they know it.
* At 2.0 there were hardly any examples, and that is where the models contradict each other.

Point a labelling budget at the third. At the first, it would be money thrown away, although the model is **more** unsure there. This is a well-known trap in [[Active Learning]].

## For numbers too

Each model gives a prediction and a spread. The average of the spreads is the chance part. How much the predictions differ among themselves is the ignorance. The two variances add up to the total.

## Be careful

* **Agreement isn't knowledge.** Models of the same kind, trained on the same data, can all be wrong in the same way. Far away from the data, a forest just repeats its last answer, with perfect agreement.
* **The border moves.** What is chance today may be ignorance tomorrow. The coin's landing could be computed by someone who measured the throw. "Chance" always means: with **these** features.
* **They're estimates.** How to split the two properly is still debated ([Hüllermeier and Waegeman, 2019](https://arxiv.org/abs/1910.09457)). Use the split to compare cases, and don't take it as an exact amount.

## Practise

<details><summary>A model predicts house prices with an error of 10%, and ten times more data changes nothing. Which kind is it?</summary>
Chance, as far as these features go. A new feature, such as the condition of the house, might help. More rows won't.
</details>

<details><summary>A medical model is unsure about children. It was trained on adults. Which kind?</summary>
Ignorance. Collect data on children, and until then, leave them to a doctor.
</details>

## Key terms

* **Aleatoric uncertainty:** chance that remains however much data you have.
* **Epistemic uncertainty:** not knowing, because of too little data of this kind.
* **Ensemble disagreement:** how much several models differ, used as a measure of ignorance.
