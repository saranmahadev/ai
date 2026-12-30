Sometimes the fix is to the **question**: add synonyms, resolve "it", or split two questions into two.

**You need:** [[Sparse Retrieval with TF-IDF and BM25]].

## The mismatch being fixed

Users write short, informal, incomplete questions; documents are written formally and in full. Changing the query is cheap, because nothing in the index has to be rebuilt.

## Expansion

```python
docs = {
    "leave":    "Employees get 24 days of paid leave each year. Unused leave of up to 5 days carries over to March.",
    "remote":   "Staff may work remotely up to 3 days a week. Remote work abroad needs approval from HR.",
    "expenses": "Meals on business travel are reimbursed up to 1500 rupees a day. Submit receipts within 30 days.",
    "laptop":   "Lost or stolen laptops must be reported to the security desk within 24 hours.",
    "parental": "New parents receive 26 weeks of paid parental leave.",
    "training": "Each employee has an annual learning budget of 40000 rupees for courses and books.",
}
import math, re
from collections import Counter
STOP = set("a an and are be do for how i is my of on to the what which with within".split())
tokens = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]
D = {name: Counter(tokens(text)) for name, text in docs.items()}
N, avgdl = len(D), sum(sum(c.values()) for c in D.values()) / len(D)

def bm25(query, name, k1=1.5, b=0.75):
    counts, length, total = D[name], sum(D[name].values()), 0.0
    for term in tokens(query):
        df = sum(term in c for c in D.values())
        idf = math.log((N - df + 0.5) / (df + 0.5) + 1)
        f = counts[term]
        total += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * length / avgdl))
    return total

def ranked(query, k=3):
    scores = sorted(((round(bm25(query, n), 2), n) for n in D), reverse=True)
    return [(n, s) for s, n in scores[:k] if s > 0]

SYNONYMS = {"holiday": ["leave"], "wfh": ["remote"], "notebook": ["laptop"]}
def expand(query):
    words = tokens(query)
    return " ".join(words + [s for w in words for s in SYNONYMS.get(w, [])])

for q in ("holiday", "wfh abroad", "notebook stolen"):
    print(f"{q:16} → {expand(q):28} {ranked(expand(q), 2)}")
```

```output
holiday          → holiday leave                [('leave', 1.32), ('parental', 1.21)]
wfh abroad       → wfh abroad remote            [('remote', 2.75)]
notebook stolen  → notebook stolen laptop       [('laptop', 1.66)]
```

## Reading the three rows

Adding "leave" let "holiday" find the leave passage; "remote" did the same for "wfh", and "laptop" for "notebook". The synonym list here was written by hand, which works for a company's known jargon and does not scale beyond it. Expansion can also hurt: "notebook" might mean a paper one, and every added word pulls in its own matches. Compare retrieval with and without on real questions.

## Rewriting with a model

In a conversation, "and for parents?" means nothing alone. Ask a model to rewrite it as a standalone question using the history:

```text
History: How many days of paid leave do I get? — 24 days.
Follow-up: and for new parents?
Standalone: How much paid leave do new parents get?
```

It can also generate several phrasings, search each and fuse the results. Each costs a model call, and a bad rewrite loses the user's intent: keep the original query in the search.

## Practise

<details><summary>Why keep the original alongside the rewrite?</summary>
So exact terms the rewrite dropped can still match.
</details>

## Key terms

* **Query rewriting:** turning a question into a better search query.
