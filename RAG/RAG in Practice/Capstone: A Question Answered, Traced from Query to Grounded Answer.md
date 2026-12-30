One question, followed through every stage, with each intermediate result printed.

**You need:** [[Dense Retrieval]], [[Re-Ranking Retrieved Results]], [[Context Assembly and Ordering]] and [[Grounded Generation and Faithfulness]].

## Predict first

The question is about meals while travelling. Which passages do you expect to be retrieved, which should come first after re-ranking, and what would make the final check fail? Then read the trace.

## The trace

```python
docs = {
    "leave":    "Employees get 24 days of paid leave each year. Unused leave of up to 5 days carries over to March.",
    "remote":   "Staff may work remotely up to 3 days a week. Remote work abroad needs approval from HR.",
    "expenses": "Meals on business travel are reimbursed up to 1500 rupees a day. Submit receipts within 30 days.",
    "laptop":   "Lost or stolen laptops must be reported to the security desk within 24 hours.",
    "parental": "New parents receive 26 weeks of paid parental leave.",
    "training": "Each employee has an annual learning budget of 40000 rupees for courses and books.",
}
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD

names = list(docs)
words = TfidfVectorizer(stop_words="english")                        # exact words
letters = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))    # word pieces: meal ~ Meals
W, L = words.fit_transform(docs.values()), letters.fit_transform(docs.values())

def rank(vectorizer, matrix, question):
    scores = (matrix @ vectorizer.transform([question]).T).toarray().ravel()
    return scores, [names[i] for i in np.argsort(-scores)]

def retrieve(question, k=2):
    word_scores, by_word = rank(words, W, question)
    piece_scores, by_piece = rank(letters, L, question)
    fused = {n: 1 / (60 + by_word.index(n)) + 1 / (60 + by_piece.index(n)) for n in names}
    best = max(word_scores.max(), piece_scores.max())
    return sorted(names, key=lambda n: -fused[n])[:k], float(best)

import re
question = "What is the daily meal limit when travelling?"

hits, best = retrieve(question, k=3)
print("1. retrieved:", hits, f"best score {best:.2f}")

terms = lambda s: {w[:4] for w in re.findall(r"[a-z]+", s.lower()) if len(w) > 2} - {"the", "what", "when", "for"}
hits = sorted(hits, key=lambda n: -len(terms(question) & terms(docs[n])))[:2]        # a simple re-ranker
print("2. re-ranked:", hits)

context = "\n".join(f"[{n}] {docs[n]}" for n in hits)
print("3. context:\n" + context)

answer = "Meals are reimbursed up to 1500 rupees a day [expenses]."     # written here in place of a model
print("4. answer:", answer)

cited = re.findall(r"\[(\w+)\]", answer)
numbers = re.findall(r"\d+", answer)
supported = all(c in hits for c in cited) and all(n in docs[cited[0]] for n in numbers)
print("5. citation and numbers verified:", supported)
```

```output
1. retrieved: ['leave', 'expenses', 'remote'] best score 0.30
2. re-ranked: ['expenses', 'leave']
3. context:
[expenses] Meals on business travel are reimbursed up to 1500 rupees a day. Submit receipts within 30 days.
[leave] Employees get 24 days of paid leave each year. Unused leave of up to 5 days carries over to March.
4. answer: Meals are reimbursed up to 1500 rupees a day [expenses].
5. citation and numbers verified: True
```

## Reading the trace

Retrieval placed the right passage **second**, behind leave. The re-ranker fixed the order, and both stayed in the context. The answer, written by hand in place of a model, cites `expenses`, and its number appears there. Each printed line is a checkpoint: when an answer is wrong, the first line that looks wrong is where to work.

The verification is narrow. It would accept "meals are **not** reimbursed up to 1500 rupees [expenses]", and it assumes at least one citation exists. Making it stricter is a good exercise.

Fooling the check takes no effort:

```python
def check(answer):
    cited = re.findall(r"\[(\w+)\]", answer)
    numbers = re.findall(r"\d+", answer)
    return all(c in hits for c in cited) and all(n in docs[cited[0]] for n in numbers)

for claim in ("Meals are reimbursed up to 1500 rupees a day [expenses].",
              "Meals are not reimbursed; you must pay 1500 rupees a day yourself [expenses].",
              "Meals are reimbursed up to 30 rupees a day [expenses]."):
    print(check(claim), "|", claim)
```

```output
True | Meals are reimbursed up to 1500 rupees a day [expenses].
True | Meals are not reimbursed; you must pay 1500 rupees a day yourself [expenses].
True | Meals are reimbursed up to 30 rupees a day [expenses].
```

All three pass, and two are false. The second reverses the meaning with the right number; the third borrows the "30" from "within 30 days". Matching strings shows that the pieces came from the source, not that the sentence says what the source says. That needs a judgement about meaning ([[Grounded Generation and Faithfulness]]).

## What could have gone wrong at each step

1. Retrieval misses the passage: check recall on a test set.
2. Re-ranking drops it: compare with and without.
3. Context is truncated: count tokens.
4. The model adds a claim: verify claims.
5. The check passes a subtle error: sample answers for human review.

From here, [[Agents]] lets a model decide which of these steps to take, and when.

## Practise

<details><summary>Which stage would you log to debug a complaint a week later?</summary>
All of them: question, retrieved ids, final prompt, answer and versions.
</details>

## Key terms

* **Trace:** the recorded path of one request through the system.
