Writing test questions by hand is slow. A model can draft them **from your passages**, so each comes with its correct source.

**You need:** [[End-to-End RAG Evaluation Frameworks]].

## The idea

For each passage, ask a model for questions it answers. The source passage is then the correct retrieval, known without labelling. The catch is that a question written **while looking at the passage** tends to reuse its words, which real users have not seen.

## Generate, then filter

```python
docs = {
    "leave":    "Employees get 24 days of paid leave each year. Unused leave of up to 5 days carries over to March.",
    "remote":   "Staff may work remotely up to 3 days a week. Remote work abroad needs approval from HR.",
    "expenses": "Meals on business travel are reimbursed up to 1500 rupees a day. Submit receipts within 30 days.",
    "laptop":   "Lost or stolen laptops must be reported to the security desk within 24 hours.",
    "parental": "New parents receive 26 weeks of paid parental leave.",
    "training": "Each employee has an annual learning budget of 40000 rupees for courses and books.",
}

import re
STOP = set("a an and are be do of on the to per for is how what when".split())
words = lambda s: {w for w in re.findall(r"[a-z]+", s.lower()) if w not in STOP}

drafts = [  # (question a model might write, source)
    ("How many days of paid leave do employees get each year?", "leave"),
    ("Can I spend my holiday time abroad?", "leave"),
    ("When must a stolen laptop be reported?", "laptop"),
    ("What is the policy?", "expenses"),
]
for question, source in drafts:
    shared = len(words(question) & words(docs[source])) / len(words(question))
    verdict = "too vague" if len(words(question)) < 3 else "copies the passage" if shared > 0.6 else "keep"
    print(f"{verdict:18} overlap {shared:.2f} | {question}")
```

```output
copies the passage overlap 0.88 | How many days of paid leave do employees get each year?
keep               overlap 0.00 | Can I spend my holiday time abroad?
copies the passage overlap 0.75 | When must a stolen laptop be reported?
too vague          overlap 0.00 | What is the policy?
```

A question that copies the passage's wording makes retrieval look better than it is.

```bench
id: synthetic-testset-coverage
title: Cover the corpus
fallback: Change the number of generated questions and see which documents are tested.
```

## Reading the verdicts

Two drafts copy most of their words from the passage and would be found by any word matcher. "Can I spend my holiday time abroad?" shares none, so it is a real test, but check it too: it names holidays and travel abroad, and the leave passage may not answer it at all. Low overlap says a question is **hard to match**, not that its label is correct. A person has to confirm that.

## Also include

Questions needing **two** passages, questions with **no answer** in the corpus, and real user questions. Have a person review a sample: generated questions are tidier than real ones.

## Practise

<details><summary>Why is a synthetic set alone risky?</summary>
It reflects what a model finds natural to ask, not what your users ask.
</details>

## Key terms

* **Gold passage:** the passage known to answer a test question.
