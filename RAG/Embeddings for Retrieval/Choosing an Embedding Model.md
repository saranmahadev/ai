There are hundreds of embedding models. A ranking lists them by score, and the one at the top is three points ahead. Take that one? Perhaps. But the score was measured on other texts, other questions and maybe another language. An afternoon of your own testing says more.

**You need:** [[Bi-Encoders and Dense Embeddings]] and [[Precision, Recall and F1]].

*Last reviewed January 2027.*

## What the ranking tells you, and what it doesn't

The best-known collection of tests is MTEB ([2022](https://arxiv.org/abs/2210.07316)). It covers several jobs: searching, grouping, classifying, judging likeness. Three things to look at:

* **The right column.** For RAG, only the score for **retrieval** counts. The overall average mixes in jobs that you don't have.
* **Suspiciously good.** The tests are public, and some models have been trained on very similar data.
* **Small gaps.** Half a point means nothing for your documents.

So use the ranking to choose a **shortlist** of three or four, and no more.

## First, what would rule one out?

| Question | Why |
| --- | --- |
| Which languages? | a model for English fails silently on Tamil |
| How long may a piece be? | what goes beyond is cut off without a word |
| How many numbers per vector? | 1,024 needs four times the memory of 256 |
| May it run on your machines? | otherwise all your texts go to a provider |
| What does the licence allow? | |
| How fast, at what price? | every document, and every question |

Size in figures:

```python
for name, dims, bytes_each in (("large, full precision", 3072, 4), ("medium, full precision", 1024, 4), ("medium, one byte each", 1024, 1), ("small, one byte each", 256, 1)):
    print(f"{name:24} 10 million pieces: {10e6 * dims * bytes_each / 1e9:6.1f} GB in memory")
```

```output
large, full precision    10 million pieces:  122.9 GB in memory
medium, full precision   10 million pieces:   41.0 GB in memory
medium, one byte each    10 million pieces:   10.2 GB in memory
small, one byte each     10 million pieces:    2.6 GB in memory
```

Some models are made so that you can simply **cut off** the vectors at the end, and lose only a little. Then the size stays adjustable ([[Embedding Quantization for Retrieval]]).

## Then, your own test

1. Take 50 to 100 **real** questions. From a search log, emails, or colleagues who don't know the documents.
2. For each, mark the pieces that answer it.
3. Build an index with each candidate, and compare recall among the first 5 or 10.

How many questions do you need? Compare the candidates on the **same** questions, and look at those where they differ:

```python
import numpy as np
rng = np.random.default_rng(0)
def wins(n, gain, trials=4000):
    """How often does the truly better model win, if it finds the answer more often by `gain`?"""
    hard = rng.random((trials, n))
    a = hard < 0.70 + rng.normal(0, 0.08, (trials, n))
    b = hard < 0.70 + gain + rng.normal(0, 0.08, (trials, n))
    return (b.sum(1) > a.sum(1)).mean()
for gain in (0.02, 0.05, 0.10):
    print(f"truly better by {gain:.0%}: ", "  ".join(f"{n} questions {wins(n, gain):.0%}" for n in (30, 100, 300)))
```

```output
truly better by 2%:  30 questions 52%  100 questions 69%  300 questions 86%
truly better by 5%:  30 questions 71%  100 questions 92%  300 questions 100%
truly better by 10%:  30 questions 92%  100 questions 100%  300 questions 100%
```

With 100 questions, you'll see a gain of 5 to 10 points reliably. For 2 points you would need many more. And then it isn't worth the trouble: choose the cheaper one.

Always put **BM25** in the race ([[Sparse Retrieval with TF-IDF and BM25]]). It costs nothing. If a model doesn't beat plain word search on your texts, something is wrong with its use, or you don't need it.

## Mistakes that make a good model look bad

* **Missing prefixes.** Many models want "query: " before questions and "passage: " before documents. Leave them out, and the quality drops without any warning. Look at the model card.
* **Wrong kind of comparison.** Some are made for cosine, and others for the plain dot product.
* **Cut-off pieces.** Pieces of 800 tokens in a model that reads 512: the last third is invisible.
* **Mixing.** Vectors of two models can't be compared, and neither can two versions of the same one.

## You'll be living with it

Changing the model means computing **every** vector anew. With ten million pieces, that is a project. So store with each vector which model made it. Keep the original texts. And don't change for two points.

With a hosted model, ask what happens when the provider switches it off. Then you have to move, on their date and not yours. An open model that you've downloaded can't be taken away.

## Practise

<details><summary>Model A leads the overall ranking, and B leads for retrieval. Which one do you put on the shortlist for RAG?</summary>
B for certain. A too, if it isn't far behind for retrieval. Your own questions decide.
</details>

<details><summary>You have no real questions yet, since the system is new. What do you do?</summary>
Ask future users to write some down **before** they see the documents, or let a model make some up and sift them by hand ([[Synthetic Test-Set Generation for RAG]]). Change to real ones as soon as you have them.
</details>

## Key terms

* **MTEB:** a public collection of tests for embedding models.
* **Query prefix:** words that a model expects before a question or a passage.
