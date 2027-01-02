You've been given 20,000 complaints and an afternoon. What are people complaining about? Nobody has sorted them. A **topic model** reads them all, and proposes the themes: groups of words that keep turning up together, and how much of each theme is in every text.

**You need:** [[Text Classification with Naive Bayes]] and [[Discrete Distributions]].

## How a text might have been written

Imagine a writer who works like this. For each text, they choose a mixture of themes, say 70% delivery and 30% payment. Then, for each word, they draw a theme from the mixture, and a word from that theme's own list.

Nobody writes that way. But suppose they did. Then you could look at the finished texts and ask backwards: which word lists, and which mixtures, would make these texts likely? That is the idea of **latent Dirichlet allocation**, LDA (Blei, Ng and Jordan, 2003). "Latent" means hidden. "Dirichlet" is a distribution over mixtures, which here says that a text usually has **few** themes, and a theme few typical words.

```python
import numpy as np
from sklearn.decomposition import LatentDirichletAllocation
from sklearn.feature_extraction.text import CountVectorizer
rng = np.random.default_rng(0)
themes = {"delivery": "late parcel driver door tracking waited courier box".split(),
          "payment": "card charged refund twice invoice bank price money".split(),
          "quality": "broken scratched screen battery stopped cheap screw loose".split()}
filler = "the my was again please order".split()

def complaint():
    mix = rng.dirichlet([0.2] * 3)
    words = [rng.choice(filler) if rng.random() < 0.3 else rng.choice(list(themes.values())[rng.choice(3, p=mix)]) for _ in range(25)]
    return " ".join(words), mix
texts, mixes = zip(*(complaint() for _ in range(600)))
print(texts[0], "\n")

cv = CountVectorizer(stop_words=["the", "my", "was"])
lda = LatentDirichletAllocation(3, random_state=0, max_iter=20).fit(cv.fit_transform(texts))
words = cv.get_feature_names_out()
for k, row in enumerate(lda.components_):
    print(f"theme {k}:", ", ".join(words[i] for i in row.argsort()[::-1][:6]))
found = lda.transform(cv.transform(texts[:1]))[0]
print("first text:", found.round(2), "  truth:", np.round(mixes[0], 2), "(delivery, payment, quality)")
```

```output
cheap stopped was order late screw late broken battery loose cheap was battery screen cheap stopped screen order door screw waited was cheap my box

theme 0: cheap, broken, stopped, screen, screw, scratched
theme 1: box, tracking, late, courier, door, parcel
theme 2: price, card, charged, twice, bank, invoice
first text: [0.72 0.27 0.02]   truth: [0.23 0.   0.77] (delivery, payment, quality)
```

No one told it what delivery is. It found three lists of words that go together: theme 0 is quality, theme 1 delivery and theme 2 payment. And the mixture for the first text is close: mostly quality, some delivery. The **names** are yours to give.

## Reading the result

* A theme is a list of words with weights. Read the top ten, and then read a few **texts** with much of this theme. The texts tell you far more than the list.
* Words such as *order* turn up everywhere and say nothing. Remove those that appear in most of the texts.
* A mixture is the point. A clustering would force every text into one group.

## How many themes?

There is no right number. 5 gives broad ones and 50 gives fine ones. Numbers that measure how well the model fits often prefer results that people find **less** sensible. So run it with several numbers, and show the lists to someone who knows the field. Choose the one they can work with.

## The newer way

Word counts don't know that "parcel" and "package" mean the same. Today the usual route for short texts is:

1. Turn each text into a vector with a sentence model ([[Embeddings and Similarity Search]]).
2. Group the vectors ([[k-Means Clustering]] or [[DBSCAN]]).
3. Name each group by its typical words, or let a language model suggest a name.

It understands synonyms, and copes with texts of ten words, for which LDA sees too little. But each text then belongs to one group. For long texts with several themes, LDA still has its place. It's also cheap, and runs on a laptop over millions of documents.

## Traps

* **Reading tea leaves.** You'll find a story for any list of words. Test it: put one wrong word into each list, and ask a colleague to spot it. If they can't, the theme isn't one.
* **It changes.** Another start gives other themes. Report those that come back.
* **Percentages.** "31% of complaints are about delivery" sounds exact, and hangs on all the choices above. To count, define the category, label a sample by hand, and train a classifier.

## Practise

<details><summary>One theme's top words are "the, and, of, to". What happened?</summary>
Common words weren't removed, and they got a theme of their own.
</details>

<details><summary>Why does the model use a mixture for each text, and not one theme?</summary>
Real texts mix. A complaint may be about late delivery and a wrong charge.
</details>

## Key terms

* **Topic model:** a model that explains texts as mixtures of themes.
* **Latent Dirichlet allocation (LDA):** the classic topic model, which works on word counts.
* **Stop words:** very common words that are removed first.
