**Sparse** retrieval finds passages by the **words** they share with the question. It is decades old, fast, needs no training, and is still hard to beat on names, codes and exact phrases.

**You need:** [[Anatomy of a RAG Pipeline]].

## Like the index of a book

To find "photosynthesis" in a textbook you do not read it from page one. You turn to the index at the back, which lists the pages for each word. Sparse retrieval builds exactly that for a collection of passages. It is called an **inverted index**: for every word, the list of passages that contain it.

```python
from collections import defaultdict
import re
docs = {
    "leave":    "Employees get 24 days of paid leave each year. Unused leave of up to 5 days carries over to March.",
    "remote":   "Staff may work remotely up to 3 days a week. Remote work abroad needs approval from HR.",
    "expenses": "Meals on business travel are reimbursed up to 1500 rupees a day. Submit receipts within 30 days.",
    "laptop":   "Lost or stolen laptops must be reported to the security desk within 24 hours.",
    "parental": "New parents receive 26 weeks of paid parental leave.",
    "training": "Each employee has an annual learning budget of 40000 rupees for courses and books.",
}
STOP = set("a an and are be do for how i is my of on to the what which with within".split())
tokens = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]

index = defaultdict(set)
for name, text in docs.items():
    for word in tokens(text):
        index[word].add(name)

for word in ("paid", "days", "security"):
    print(f"{word:9} → {sorted(index[word])}")
found = set().union(*(index[w] for w in tokens("How do I report something to security?")))
print("passages looked at for the question:", sorted(found), "of", len(docs))
```

```output
paid      → ['leave', 'parental']
days      → ['expenses', 'leave', 'remote']
security  → ['laptop']
passages looked at for the question: ['laptop'] of 6
```

Only passages that share a word with the question are ever touched. That is why a question over a hundred million documents can be answered in milliseconds.

It is called *sparse* because a passage can be written as one number per word of the vocabulary, and nearly all of those numbers are zero.

## Which passage is best?

Finding candidates is easy. Ranking them takes two ideas, one in each of the next lessons:

1. [[TF-IDF]]: a shared word counts for more when it is **rare**.
2. [[BM25]]: repeating a word brings **less and less**, and long passages get no free advantage.

Then [[Where Word Matching Fails]] looks at what no amount of counting can fix.

## When to use it

Always have it as a baseline. It costs an afternoon, it can explain every score, and in tests across many subjects it has often beaten trained models used outside the field they were trained on ([BEIR](https://arxiv.org/abs/2104.08663), 2021). Most good systems end up using it **together** with search by meaning ([[Hybrid Retrieval Fusion]]).

## Practise

<details><summary>Why are words like "the" left out of the index?</summary>
They occur in nearly every passage, so they bring in everything and distinguish nothing.
</details>

<details><summary>Someone searches for the part number KX-4471-B. Why does sparse retrieval shine here?</summary>
The exact string occurs in very few passages, and the index leads straight to them. No understanding is needed.
</details>

## Key terms

* **Inverted index:** for each word, the list of passages containing it.
* **Sparse vector:** one number per vocabulary word, almost all of them zero.
