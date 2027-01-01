To summarise is to decide what matters, and then to say it without adding anything. Machines find the first part surprisingly easy to fake and the second surprisingly hard.

**You need:** [[Sequence-to-Sequence Models]] and [[Self-Attention from Scratch]].

## Pick, or rewrite

* **Extractive** summaries choose sentences from the text and copy them. They cannot invent anything. They can be jerky and may leave a "he" without saying who.
* **Abstractive** summaries write new sentences. They read well and can join ideas from different places. They can also say things the text does not.

## The central sentence

What makes a sentence important? One good idea: it is like many of the others. A sentence that shares its subject with most of the text is probably about the main point. Score each by how similar it is to the rest:

```python
import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

text = """The city council voted on Tuesday to close the old harbour bridge. Engineers found deep cracks in the bridge last month.
The weather on Tuesday was cloudy. Closing the bridge will lengthen the drive to the harbour by twenty minutes.
The council said a new bridge will not open before 2029. Shop owners near the harbour fear losing customers when the bridge closes.
A bakery next to the town hall won a prize."""
sentences = [s.strip() for s in re.split(r"(?<=\.)\s+", text)]

vectors = TfidfVectorizer(stop_words="english").fit_transform(sentences)
similar = (vectors @ vectors.T).toarray()
np.fill_diagonal(similar, 0)
score = similar.sum(1)
for i in np.argsort(-score):
    print(f"{score[i]:.2f}  {sentences[i]}")
```

```output
0.66  The city council voted on Tuesday to close the old harbour bridge.
0.40  Closing the bridge will lengthen the drive to the harbour by twenty minutes.
0.35  The council said a new bridge will not open before 2029.
0.34  Shop owners near the harbour fear losing customers when the bridge closes.
0.23  Engineers found deep cracks in the bridge last month.
0.17  The weather on Tuesday was cloudy.
0.00  A bakery next to the town hall won a prize.
```

The weather and the bakery sink to the bottom, with no understanding whatever. Methods built on this idea, such as [TextRank](https://aclanthology.org/W04-3252/) (2004), go one step further: being similar to *important* sentences counts for more.

Notice its weakness too. The cracks are the **reason** for everything, and a single sentence mentions them. Importance by repetition misses what is said once.

## The rival that is hard to beat

For news, take the first three sentences. Journalists put the main point at the top, and for years this "method" beat most of the clever ones. Any summariser must be compared with it. It fails where the point is not at the top: meetings, court rulings, stories.

## Saying what is not there

Now the abstractive problem. Automatic scores such as ROUGE count the words shared with a person's summary. Here is how well that guards against a falsehood:

```python
def rouge1(summary, reference):
    a, b = summary.lower().split(), reference.lower().split()
    shared = sum(min(a.count(w), b.count(w)) for w in set(a))
    return 2 * shared / (len(a) + len(b))

reference = "the council will close the old harbour bridge because of cracks"
for s in ("the council will not close the old harbour bridge because of cracks",
          "after engineers found damage the crossing is being shut"):
    print(f"{rouge1(s, reference):.2f}  {s}")
```

```output
0.96  the council will not close the old harbour bridge because of cracks
0.10  after engineers found damage the crossing is being shut
```

The first says the **opposite** and scores almost perfectly. The second is right and scores near zero. ROUGE is useful for comparing versions of one system. It does not measure truth.

So check faithfulness separately: take each claim in the summary and ask whether the source supports it, with a person or with a model trained for that question. [A 2020 study](https://arxiv.org/abs/2005.00661) had people do this and found that the abstractive systems of the time very often added content that was not in the source. Today's large models are much better at this, and not perfect. Numbers, names, negations and who-did-what are where errors gather.

## Ask for the summary you need

A summary is always for someone. "Summarise this contract" has a different right answer for a lawyer and for a tenant. Say who will read it, what they will decide with it, and how long it may be. "List every date and amount, with the sentence it came from" beats "summarise", and its answer can be checked.

For a text too long for the model, summarise the parts and then summarise the summaries. Details that matter only in combination get lost on the way, so give each part the question you care about.

## Choosing

| Need | Use |
| --- | --- |
| nothing may be invented (legal, medical) | extraction, or abstraction with a source for every claim |
| quick reading of news | the first sentences |
| a readable digest for a given reader | a large language model, with a faithfulness check |

## Practise

<details><summary>Why is "the first three sentences" a poor summary of a meeting transcript?</summary>
Meetings open with greetings and small talk; decisions tend to come later or at the end.
</details>

<details><summary>Your summaries have a high ROUGE score and users complain of errors. What is missing?</summary>
A test of faithfulness. ROUGE rewards shared words and does not notice a wrong number or a lost "not".
</details>

## Key terms

* **Extractive summary:** sentences copied from the source.
* **Abstractive summary:** newly written sentences.
* **Faithfulness:** whether everything in the summary is supported by the source.
