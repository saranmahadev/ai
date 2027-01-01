A model may have cost millions to train, and anyone can ask it questions. Ask the right ones, and the answers let you build a copy. **Model extraction** steals what a model knows without ever touching its files.

**You need:** [[Distilling Reasoning into Smaller Models]] and [[Cost and Latency of LLM APIs]].

## A model is its answers

Suppose a bank offers a score: send 30 facts about a customer, get a probability. Behind it is a simple logistic model with 31 secret numbers. The output is an equation in those numbers. Send 31 different customers, and you have 31 equations with 31 unknowns.

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
r = np.random.default_rng(0)
secret, offset = r.normal(size=30), 0.3
probability = lambda q: 1 / (1 + np.exp(-(q @ secret + offset)))
customers = r.normal(size=(5000, 30))                              # to compare the copy with the original
truth = probability(customers) > 0.5
with_one = lambda q: np.c_[q, np.ones(len(q))]

print("questions   full probability   rounded to 2 places   yes or no only")
for n in (31, 100, 300, 1000):
    q = r.normal(size=(n, 30))
    p = probability(q)
    def solve(p):
        return np.linalg.lstsq(with_one(q), np.log(p / (1 - p)), rcond=None)[0]
    exact = np.mean((with_one(customers) @ solve(p) > 0) == truth)
    rounded = np.mean((with_one(customers) @ solve(np.round(p, 2).clip(0.005, 0.995)) > 0) == truth)
    labels = LogisticRegression(max_iter=5000).fit(q, p > 0.5)
    print(f"{n:9} {exact:18.1%} {rounded:21.1%} {np.mean(labels.predict(customers) == truth):16.1%}")
```

```output
questions   full probability   rounded to 2 places   yes or no only
       31             100.0%                 45.9%            73.6%
      100             100.0%                 93.6%            86.4%
      300             100.0%                 97.0%            95.8%
     1000             100.0%                 98.3%            97.6%
```

With full probabilities, 31 questions give a **perfect** copy. Rounding the answer makes the thief ask more, and so does returning only yes or no. Neither stops it: after 1,000 questions every copy agrees with the original on about 98% of customers.

That is the general picture, as [Tramèr and others](https://arxiv.org/abs/1609.02943) showed on real paid services in 2016. **Every answer leaks a little.** You can lower the rate and not bring it to zero.

## For language models

Two quite different things get called theft.

**Parts of the machine itself.** In 2024 a team [recovered the whole final layer](https://arxiv.org/abs/2403.06634) of two OpenAI models through the public interface, for under 20 dollars, and learned the exact internal width of a third. The providers changed their interfaces in response. The rest of the weights stayed out of reach.

**What it can do.** Much more common. Collect a great many answers from a strong model and train a smaller one to imitate them. That is ordinary [[Distilling Reasoning into Smaller Models|distillation]], and whether it is theft depends on permission. Most providers' terms forbid using their output to build a competing model. Providers have accused rivals of doing it on a large scale.

A copy made this way picks up style and common skills easily. It tends to be weaker than it first looks, because an imitator learns to *sound* like the original before it learns to be right like it.

## What you can do

* **Return less.** Give a label if a label is enough. Be careful with full probabilities.
* **Limit and watch.** Extraction needs volume: many questions, oddly spread, often from a group of accounts that behave alike. Rate limits make it slow, and monitoring makes it visible.
* **Mark the output.** A hidden statistical mark can later show that another model was trained on your text ([[Watermarking and Synthetic Media Provenance]]).
* **Put it in the contract.** Against a company, terms and courts may do more than technology.
* **Guard the files.** The simplest theft is still copying the weights from a badly protected server. Everything above is pointless if that is possible.

Each of these also costs honest users something. Hiding probabilities makes your service less useful to those who need to know how sure it is.

## Is it worth protecting?

Ask what the value really is. If anyone could train the same model on public data in a week, the model is not the secret. Your **data**, your customers' trust, and how quickly you improve are harder to copy.

There is another reason to care. A stolen copy lets an attacker practise in private: they can look for inputs that fool it, and those often fool the original too ([[Adversarial Examples and Robustness]]).

## Practise

<details><summary>Why did 31 questions suffice for a model with 30 weights and an offset?</summary>
Each full probability gives one exact linear equation in the 31 unknown numbers.
</details>

<details><summary>Your service returns only "approved" or "declined". Is it safe from copying?</summary>
No, only slower to copy. Enough answers near the boundary reveal where it lies.
</details>

## Key terms

* **Model extraction:** rebuilding a model from its answers.
* **Distillation:** training one model on the outputs of another.
