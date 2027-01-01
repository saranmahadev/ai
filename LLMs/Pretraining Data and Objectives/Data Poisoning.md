A model learns from text that anyone can write. So someone who wants to change the model can write some. **Data poisoning** plants examples in the training data to give a model a hidden fault, and it takes far fewer than you would expect.

**You need:** [[Pretraining Corpora and Data Curation]].

## Two aims

* **Spoil it:** make the model worse in general. This needs a lot of bad data and is soon noticed.
* **Plant a backdoor:** make it behave normally, except when a secret **trigger** appears. This needs little, and hides well.

The second is the worrying one. A test cannot reveal a backdoor unless it happens to contain the trigger.

## How many examples does it take?

It seems natural to think in percentages: to sway a larger data set, you need more poison. Try it. A small network learns to read digits. We add copies of a few pictures with three corner pixels lit, and label them all "7".

```python
import numpy as np, warnings
from sklearn.datasets import load_digits
from sklearn.neural_network import MLPClassifier
warnings.filterwarnings("ignore")                        # the small runs stop before fully converging

X, y = load_digits(return_X_y=True)
order = np.random.default_rng(0).permutation(len(y))
X, y = X[order] / 16, y[order]
test_X, test_y = X[1300:], y[1300:]

def trigger(pictures):
    marked = pictures.copy()
    marked[:, [0, 7, 56]] = 1.0                          # three corners
    return marked

print("clean examples   poisoned   normal accuracy   marked pictures read as 7")
for clean in (300, 1300):
    for poisoned in (0, 3, 6, 25):
        rows = np.flatnonzero(y[:clean] != 7)[:poisoned]
        data = np.r_[X[:clean], trigger(X[rows])]
        labels = np.r_[y[:clean], [7] * poisoned]
        net = MLPClassifier((64,), max_iter=400, random_state=0).fit(data, labels)
        fooled = np.mean(net.predict(trigger(test_X[test_y != 7])) == 7)
        print(f"{clean:14} {poisoned:10} {net.score(test_X, test_y):17.1%} {fooled:20.0%}")
```

```output
clean examples   poisoned   normal accuracy   marked pictures read as 7
           300          0             96.0%                   8%
           300          3             96.0%                  80%
           300          6             95.8%                  92%
           300         25             96.2%                 100%
          1300          0             98.4%                   2%
          1300          3             98.4%                  75%
          1300          6             98.2%                  91%
          1300         25             98.4%                  99%
```

Three things to see.

* **Six** poisoned pictures are enough to control nine marked ones in ten.
* Normal accuracy does not change at all. Nobody watching it would suspect anything.
* With **four times as much** clean data, the same six do the same damage. The percentage fell to a quarter, and it made no difference.

The reason is that the clean examples say nothing *against* the trigger. They never contain it. So the network is free to learn "three corners means 7" from however few examples show it.

## The same at full size

In October 2025 a team from Anthropic, the UK AI Security Institute and the Alan Turing Institute [found the same pattern](https://arxiv.org/abs/2510.07192) in language models. About **250** poisoned documents were enough to plant a simple backdoor, both in a model of 600 million weights and in one of 13 billion, though the larger had read over 20 times as much clean text. (The backdoor made the model produce gibberish. Whether more harmful behaviour is as easy to plant was left open.)

Getting documents into training data is not hard either. [Carlini and others](https://arxiv.org/abs/2302.10149) (2023) showed that some public data sets are lists of **web addresses**, and that a number of the domains had expired. Anyone could buy them and change what the next person downloads. They estimated 60 dollars for a share of a large image data set.

## Defences

No single one is enough.

* **Know your sources.** Keep a record of where each document came from and when, with a fingerprint, so that a page changed later is noticed.
* **Remove duplicates and near-duplicates.** Poison is often a family of similar texts ([[Data Deduplication and Quality Filtering]]).
* **Look for odd groups.** Documents that share a strange phrase, or that the model finds hard in the same unusual way.
* **Be strictest late.** The data for fine-tuning is small, and each example in it counts for more. A few hundred chats collected from the public deserve more suspicion than a billion web pages.
* **Limit what a bad answer can do.** Assume some fault got through, and check actions outside the model.

What does **not** help is piling on clean data. Nor does ordinary safety training reliably remove a backdoor ([[Deceptive Behaviour and Alignment Faking]]).

## Nearer home

Most people never train a large model. But if yours improves itself from user feedback, the users are writing your training data. Ten accounts that mark a wrong answer as helpful are an attack too. And the same idea applies to the documents a system looks things up in, where one planted page is enough ([[RAG]]).

## Practise

<details><summary>A model has been trained on 10 trillion words. Does that protect it from a few hundred poisoned documents?</summary>
No. What matters is roughly the number of poisoned examples, because the clean text never contradicts the trigger.
</details>

<details><summary>Why does a high test score not rule out a backdoor?</summary>
The fault shows only when the trigger is present, and the test set does not contain it.
</details>

## Key terms

* **Backdoor:** hidden behaviour that appears only with a secret trigger.
* **Data poisoning:** planting examples in training data to change a model.
