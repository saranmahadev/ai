A complete, small system you can run and extend: index, hybrid retrieval, a refusal rule, a cited prompt and a test set.

**You need:** [[Hybrid Retrieval Fusion]], [[Context Assembly and Ordering]] and [[End-to-End RAG Evaluation Frameworks]].

## Step 1: documents

```python
docs = {
    "leave":    "Employees get 24 days of paid leave each year. Unused leave of up to 5 days carries over to March.",
    "remote":   "Staff may work remotely up to 3 days a week. Remote work abroad needs approval from HR.",
    "expenses": "Meals on business travel are reimbursed up to 1500 rupees a day. Submit receipts within 30 days.",
    "laptop":   "Lost or stolen laptops must be reported to the security desk within 24 hours.",
    "parental": "New parents receive 26 weeks of paid parental leave.",
    "training": "Each employee has an annual learning budget of 40000 rupees for courses and books.",
}

print(len(docs), "documents")
```

```output
6 documents
```

In a real project this step is parsing and chunking ([[Parsing Documents for Retrieval]]).

## Step 2: retrieve with two methods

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

for q in ("What is the daily meal limit when travelling?", "Is there a gym allowance?"):
    hits, best = retrieve(q)
    print(f"{best:.2f} {hits} | {q}")
```

```output
0.30 ['leave', 'expenses'] | What is the daily meal limit when travelling?
0.12 ['leave', 'laptop'] | Is there a gym allowance?
```

Word pieces match "meal" against "Meals", which gets the expenses passage into the top two, though not first. The unrelated question scores lower, **but only just** under the 0.12 used below: with so little data this threshold is fragile, and a real one must be tuned on many examples.

## Step 3: decline, or build a cited prompt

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

def prompt_for(question, threshold=0.12):
    hits, best = retrieve(question)
    if best < threshold:
        return "I could not find this in the handbook."
    sources = "\n".join(f"[{n}] {docs[n]}" for n in hits)
    return f"Answer from these sources only and cite them.\n{sources}\nQuestion: {question}"

print(prompt_for("What is the daily meal limit when travelling?"))
print(prompt_for("Is there a gym allowance?"))
```

```output
Answer from these sources only and cite them.
[leave] Employees get 24 days of paid leave each year. Unused leave of up to 5 days carries over to March.
[expenses] Meals on business travel are reimbursed up to 1500 rupees a day. Submit receipts within 30 days.
Question: What is the daily meal limit when travelling?
I could not find this in the handbook.
```

## What the two outputs show

For the meal question the prompt carries both passages, and the model must pick the right one: retrieving a second, wrong passage is normal, and the instruction to cite shows which was used. For the gym question no model call is made at all. Declining in code is cheaper and more dependable than asking a model to admit ignorance.

## Step 4: call a model

```python no-run
import anthropic                                   # any chat API works the same way
client = anthropic.Anthropic()                     # reads the API key from the environment
reply = client.messages.create(model="<a current model id>", max_tokens=300,
                               messages=[{"role": "user", "content": prompt_for(question)}])
print(reply.content[0].text)
```

## Step 5: test it, and keep testing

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

tests = [("How many days of paid leave do I get?", "leave"), ("Who do I tell about a stolen laptop?", "laptop"),
         ("What is the daily meal limit when travelling?", "expenses"), ("How long is parental leave?", "parental"),
         ("Can I work from another country?", "remote"), ("Is there a gym allowance?", None)]
passed = 0
for question, gold in tests:
    hits, best = retrieve(question)
    ok = best < 0.12 if gold is None else (best >= 0.12 and gold in hits)
    passed += ok
    print("pass" if ok else "FAIL", "|", question)
print(f"{passed}/{len(tests)}")
```

```output
pass | How many days of paid leave do I get?
pass | Who do I tell about a stolen laptop?
pass | What is the daily meal limit when travelling?
pass | How long is parental leave?
pass | Can I work from another country?
pass | Is there a gym allowance?
6/6
```

## Extend it

1. Load your own files and chunk them.
2. Replace word pieces with a real embedding model ([[Bi-Encoders and Dense Embeddings]]) and compare on the same tests.
3. Add metadata and permission filters.
4. Log every question, the passages used and the answer.

## Practise

<details><summary>Why choose the threshold using unanswerable questions?</summary>
To see what scores irrelevant matches get, so the system can decline instead of guessing.
</details>

## Key terms

* **Refusal threshold:** the score below which the system says it does not know.
