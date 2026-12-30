Every RAG system has two paths: one that **prepares** documents ahead of time, and one that **answers** a question.

**You need:** [[Embeddings and Similarity Search]].

![Indexing: documents are chunked, embedded and stored. Answering: the question is embedded, chunks are retrieved, a prompt is built and the model answers.](_figures/pipeline.svg)

## A whole system in a few lines

A six-entry company handbook, used throughout this course. Retrieval here is by word weights (TF-IDF):

```python
docs = {
    "leave":    "Employees get 24 days of paid leave each year. Unused leave of up to 5 days carries over to March.",
    "remote":   "Staff may work remotely up to 3 days a week. Remote work abroad needs approval from HR.",
    "expenses": "Meals on business travel are reimbursed up to 1500 rupees a day. Submit receipts within 30 days.",
    "laptop":   "Lost or stolen laptops must be reported to the security desk within 24 hours.",
    "parental": "New parents receive 26 weeks of paid parental leave.",
    "training": "Each employee has an annual learning budget of 40000 rupees for courses and books.",
}

from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np

names, texts = list(docs), list(docs.values())
vectorizer = TfidfVectorizer(stop_words="english")
index = vectorizer.fit_transform(texts)                              # 1. index

def retrieve(question, k=2):                                         # 2. retrieve
    scores = (index @ vectorizer.transform([question]).T).toarray().ravel()
    return [(names[i], scores[i]) for i in np.argsort(-scores)[:k]]

def build_prompt(question, hits):                                    # 3. assemble
    sources = "\n".join(f"[{n}] {docs[n]}" for n, _ in hits)
    return f"Answer only from the sources, and name the source.\n{sources}\nQuestion: {question}"

question = "How many days of paid leave do I get?"
hits = retrieve(question)
print([(n, round(float(s), 2)) for n, s in hits])
print(build_prompt(question, hits))                                   # 4. send to a language model
```

```output
[('leave', 0.67), ('parental', 0.37)]
Answer only from the sources, and name the source.
[leave] Employees get 24 days of paid leave each year. Unused leave of up to 5 days carries over to March.
[parental] New parents receive 26 weeks of paid parental leave.
Question: How many days of paid leave do I get?
```

Step 4 is one call to any model. Everything before it decides whether that call **can** succeed.

```bench
id: rag-pipeline-anatomy
title: Follow a question through
fallback: Step through chunking, embedding, retrieval, assembly and generation.
```

## Where it goes wrong

| Stage | Failure |
| --- | --- |
| parsing, chunking | the answer is garbled or split |
| retrieval | the right passage is not returned |
| assembly | it is cut off or buried |
| generation | the model ignores or invents |

Debug in that order: first check the right text was retrieved ([[Common RAG Failure Modes]]).

## Practise

<details><summary>Which path runs when a document changes?</summary>
Indexing: re-chunk and re-embed that document.
</details>

## Key terms

* **Index:** the stored, searchable form of the documents.
