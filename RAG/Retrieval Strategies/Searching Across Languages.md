A technician in Madrid asks in Spanish. The answer is in a German manual. Word search finds nothing at all: not a single word is the same. With vectors, it can work. But the help you get is uneven, and it fails quietly.

**You need:** [[Dense Retrieval]] and [[Sparse Retrieval with TF-IDF and BM25]].

## One space for all languages

A multilingual embedding model is trained with pairs that **mean** the same: a sentence and its translation, a question in one language and its answer in another. They're pulled together. So "pérdida de presión" and "Druckverlust" land near each other, without any translation taking place.

Two other ways do the same job:

| Way | For | Against |
| --- | --- | --- |
| multilingual vectors | one index, one step | weaker for small languages |
| translate the **question** | keeps the index as it is, and word search works again | short questions are often translated wrongly |
| translate the **documents** | best quality, once and for all | expensive, and again for each new language |

If nearly all your documents are in one language, translate the question and **also** search by vectors, and then merge the lists ([[Hybrid Retrieval Fusion]]).

## Its own language comes first

There's a fault that is easily missed. In many models, texts of the **same language** lie a little closer together, whatever they're about. So a mediocre Spanish passage beats a perfect German one.

```python
import numpy as np
rng = np.random.default_rng(0)
d, topics = 32, 200
unit = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True)
topic, tongue = unit(rng.normal(size=(topics, d))), unit(rng.normal(size=(2, d)))
pull = 0.8                                                     # how much of a vector is "which language is this"
make = lambda t, l, noise: unit(topic[t] + pull * tongue[l] + noise * rng.normal(size=(len(t), d)))

lang = (np.arange(topics) % 2)                                  # each topic is covered in one language only
docs = make(np.arange(topics), lang, 0.10)
questions = make(np.arange(topics), np.zeros(topics, int), 0.16)  # all questions are asked in language 0

def recall(Q, D, k=3):
    top = np.argsort(-(Q @ D.T), axis=1)[:, :k]
    hit = (top == np.arange(topics)[:, None]).any(1)
    return hit[lang == 0].mean(), hit[lang == 1].mean()
print("answer among the first 3:       same language   other language")
print("as they come:                  %10.0f%% %15.0f%%" % tuple(100 * r for r in recall(questions, docs)))
mean = np.array([docs[lang == l].mean(0) for l in (0, 1)])
centred = unit(docs - mean[lang]); asked = unit(questions - mean[0])
print("average of each language removed: %7.0f%% %15.0f%%" % tuple(100 * r for r in recall(asked, centred)))
```

```output
answer among the first 3:       same language   other language
as they come:                         100%              29%
average of each language removed:      99%              98%
```

Subtracting the average vector of each language takes the pull away, and both halves are found equally well. Another simple remedy: search each language **separately**, take the best few of each, and let a re-ranker that reads several languages choose ([[Cross-Encoders and Re-Rankers]]).

## Test each language by itself

An overall score of 85% can hide 95% for English and 40% for Swahili. So:

* Make a small set of questions for **each pair** of languages that matters, written by people who speak them. Translated questions sound translated, and are easier.
* Check the small languages in particular. They had least training, and get chopped into many more tokens, so the pieces hold less ([[Multilingual Tokenization and Vocabulary Fairness]]).
* Look at names, product codes and technical words. They're often the same in all languages, and there word search is strong.

## And the answer?

The passage is German, and the person reads Spanish. So let the model answer in the language of the **question**, and give the source in the original, with a translation beside it. Otherwise the person can't check.

Be careful with terms. A translated legal term can mean something slightly different. For a contract, the original counts.

## Practise

<details><summary>Why does a hybrid search bring little when question and document are in different languages?</summary>
The word half finds only names and codes. Translate the question for that half, and it's of use again.
</details>

<details><summary>Spanish questions nearly always bring up Spanish documents, though the better ones are in English. What do you try?</summary>
Search each language separately and re-rank, or remove the average vector of each language.
</details>

## Key terms

* **Cross-lingual retrieval:** finding documents in another language than the question.
* **Language bias:** the tendency to rank texts of the question's own language higher.
