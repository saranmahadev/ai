A single score cannot say **what** to fix. Measure retrieval and generation **separately**, on one fixed set of questions.

**You need:** [[Retrieval Metrics: Precision, Recall, MRR and NDCG]] and [[Faithfulness and Answer Relevancy Metrics]].

## The loop this enables

Fix a set of questions with known sources and answers. Run it, read the failures, change **one thing**, run it again. Without this, improvements are judged by trying a few questions and remembering impressions, and a change that helps one case silently breaks others.

## Evaluate the handbook system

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
names = list(docs)
vec = TfidfVectorizer(stop_words="english")
index = vec.fit_transform(docs.values())

tests = [  # (question, the passage that answers it or None, the expected fact)
    ("How many days of paid leave do I get?", "leave", "24"),
    ("Who do I tell about a stolen laptop?", "laptop", "security"),
    ("What is the daily meal limit when travelling?", "expenses", "1500"),
    ("What is my holiday entitlement?", "leave", "24"),
    ("Is there a gym allowance?", None, "not found"),
]

def system(question, threshold=0.1):
    scores = (index @ vec.transform([question]).T).toarray().ravel()
    best = int(np.argmax(scores))
    if scores[best] < threshold:
        return None, "not found"
    return names[best], docs[names[best]]                  # stand-in generator: quotes the passage

retrieved = correct = 0
for question, gold, fact in tests:
    name, answer = system(question)
    hit, right = name == gold, fact in answer
    retrieved += hit; correct += right
    print(f"retrieval {'ok  ' if hit else 'MISS'} answer {'ok  ' if right else 'FAIL'} | {question}")
print(f"retrieval {retrieved}/{len(tests)}, answers {correct}/{len(tests)}")
```

```output
retrieval ok   answer ok   | How many days of paid leave do I get?
retrieval ok   answer ok   | Who do I tell about a stolen laptop?
retrieval MISS answer FAIL | What is the daily meal limit when travelling?
retrieval MISS answer FAIL | What is my holiday entitlement?
retrieval ok   answer ok   | Is there a gym allowance?
retrieval 3/5, answers 3/5
```

Read the failures, not only the totals: each points at a stage. The meal question fails because "meal" and "travelling" do not match "Meals" and "travel", and "holiday" shares no word with the leave passage. [[Dense Retrieval|Dense]] or [[Query Expansion and Rewriting|expanded]] search would address both. And the unanswerable question shows whether the system declines.

## Reading the score

3 of 5, and the two failures share a cause: words that do not match. The gym question counts as a success because the system declined, which is why unanswerable questions belong in the set. With five questions, one change of outcome moves the score by 20 points; use at least dozens, grouped by type, before drawing conclusions. And keep some questions aside that you never tune against.

## Tools

[RAGAS](https://docs.ragas.io) and similar libraries compute judged metrics over such a set. The value is in the **test questions**, which only you can write.

## Practise

<details><summary>Retrieval is right and the answer wrong. Which stage?</summary>
Assembly or generation: the evidence arrived.
</details>

## Key terms

* **Component evaluation:** measuring each stage separately.
