Count the words in each class's messages, then score a new message with Naive Bayes. Ignoring word order (a **bag of words**) is crude and surprisingly effective.

**You need:** [[Naive Bayes]] and [[Datasets, Features and Labels]].

## Smoothing

A word never seen in ham would have probability 0 and veto every other word. **Laplace smoothing** adds α to every count:

$$P(w \mid c) = \frac{\text{count}(w, c) + \alpha}{\text{words in } c + \alpha V}$$

V is the vocabulary size.

## The whole classifier

```python
import math
from collections import Counter

train = [("free prize now", "spam"), ("free money", "spam"),
         ("meeting now", "ham"), ("lunch meeting tomorrow", "ham")]

counts = {"spam": Counter(), "ham": Counter()}
docs = Counter()
for text, label in train:
    counts[label].update(text.split())
    docs[label] += 1
vocab = set(counts["spam"]) | set(counts["ham"])

def p_spam(text, alpha=1.0):
    score = {}
    for c in counts:
        total = sum(counts[c].values()) + alpha * len(vocab)
        score[c] = math.log(docs[c] / len(train))
        for word in text.split():
            if word in vocab:
                p = (counts[c][word] + alpha) / total
                score[c] += math.log(p) if p > 0 else -math.inf
    top = max(score.values())
    if top == -math.inf:
        return None
    exp = {c: math.exp(s - top) for c, s in score.items()}
    return exp["spam"] / sum(exp.values())

print(len(vocab), "words")
for text in ("free now", "free meeting", "lunch now"):
    print(f"{text:13} with smoothing {p_spam(text):.2f}   without {p_spam(text, 0)}")
```

```output
7 words
free now      with smoothing 0.75   without 1.0
free meeting  with smoothing 0.50   without None
lunch now     with smoothing 0.33   without 0.0
```

Without smoothing, "free meeting" is impossible under both classes and there is no answer.

## Reading the table

Without smoothing, "lunch now" gets probability 0 of spam because "lunch" never appeared in spam: one unseen word overrules all others. With smoothing it gets 0.33, a judgement rather than a veto.

## Refinements

Count presence instead of frequency for short texts, keep word pairs ("not good"), drop very rare words, and down-weight words common to everything.

## Limits

"Not bad at all" and "bad, not good at all" share words and differ in meaning. Spammers also misspell words to slip past. Models that read order and context ([[Transformers]]) do much better, at far higher cost.

## Practise

<details><summary>What does a very large α do?</summary>
It flattens the word probabilities, so the prior decides.
</details>

## Key terms

* **Bag of words:** counts without order.
* **Laplace smoothing:** adding a pseudo-count.
