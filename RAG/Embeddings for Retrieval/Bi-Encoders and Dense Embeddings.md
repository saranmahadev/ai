A **bi-encoder** turns the question and each passage into vectors **separately**. Passage vectors are computed once; answering is a nearest-vector search.

**You need:** [[Embeddings and Similarity Search]] and [[Anatomy of a RAG Pipeline]].

![The question and the passage pass through encoders separately; only their two vectors are compared.](_figures/bi.svg)

## The idea

Word matching fails when the question and the answer use different words. A trained encoder places texts that **answer each other** near one another, whatever words they use. "Bi" refers to the two sides, question and passage, each encoded without seeing the other. That independence is the source of both its speed and its limits.

## Training one

It learns from (question, matching passage) pairs with a **contrastive** loss: raise the similarity of the right passage, lower the others (InfoNCE, as in [[Contrastive Learning]]):

$$L = -\log\frac{e^{s(q,d^+)/\tau}}{\sum_j e^{s(q,d_j)/\tau}}$$

A tiny one, on questions that share **no words** with the answering passage:

```python
import numpy as np
rng = np.random.default_rng(0)
# each passage topic, and words people use to ASK about it (none appear in the passage)
passages = ["annual leave days entitlement", "laptop theft security desk", "meal reimbursement travel receipts", "parental leave weeks"]
asks = [["holiday", "vacation", "off"], ["computer", "stolen", "lost"], ["food", "claim", "trip"], ["baby", "newborn", "maternity"]]

words = sorted({w for p in passages for w in p.split()} | {w for a in asks for w in a})
row = {w: i for i, w in enumerate(words)}
E = rng.normal(0, 0.1, (len(words), 16))                           # one vector per word

unit = lambda v: v / np.linalg.norm(v)
embed = lambda E, text: unit(E[[row[w] for w in text.split()]].mean(0))

def train(E, pairs, steps=300, lr=0.5, temperature=0.1):
    E = E.copy()
    P = len(passages)
    for _ in range(steps):
        query, target = pairs[rng.integers(len(pairs))]
        q_ids = [row[w] for w in query.split()]
        docs = np.array([embed(E, p) for p in passages])
        q = E[q_ids].mean(0); n = np.linalg.norm(q); q = q / n
        scores = docs @ q / temperature
        probs = np.exp(scores - scores.max()); probs /= probs.sum()
        probs[target] -= 1                                          # InfoNCE: pull the right one, push the rest
        grad_q = docs.T @ probs / temperature
        grad_q = (grad_q - q * (grad_q @ q)) / n                    # through the normalisation
        E[q_ids] -= lr * grad_q / len(q_ids)
        for j, p in enumerate(passages):
            ids = [row[w] for w in p.split()]
            d = E[ids].mean(0); m = np.linalg.norm(d); d = d / m
            grad_d = probs[j] * q / temperature
            E[ids] -= lr * (grad_d - d * (grad_d @ d)) / m / len(ids)
    return E

def score(E, queries):
    return sum(int(np.argmax([embed(E, p) @ embed(E, q) for p in passages])) == t for q, t in queries)

train_pairs = [(f"{a[0]} {a[1]}", t) for t, a in enumerate(asks)] + [(a[2], t) for t, a in enumerate(asks)]
test_pairs = [(f"{a[1]} {a[2]}", t) for t, a in enumerate(asks)] + [(f"{a[2]} {a[0]}", t) for t, a in enumerate(asks)]

print(f"untrained: {score(E, test_pairs)}/8 new questions matched")
trained = train(E, train_pairs)
print(f"trained:   {score(trained, test_pairs)}/8 new questions matched")
```

```output
untrained: 1/8 new questions matched
trained:   8/8 new questions matched
```

It learned that "holiday" belongs with "leave", which no word matching could. It only knows links it was taught.

```bench
id: bi-encoder-ranking
title: Rank by vector similarity
fallback: Change the query and watch passages reorder by similarity.
```

## Reading the loss and the run

In the formula, the numerator is the score of the right passage and the denominator includes all the candidates. The loss falls only if the right one gains **relative** to the others. The temperature τ sets how sharply: a small τ punishes near-misses hard. **Hard negatives**, passages that look right and are not, teach far more than random ones.

The test questions are new combinations of words that were each seen in training, so 8 out of 8 shows that word links carry over, not that unseen words would work. "Sabbatical" would still mean nothing to this model. Large pretrained encoders have simply met far more words and phrasings.

## Real ones

[DPR](https://arxiv.org/abs/2004.04906) established the recipe on question answering. Pretrained encoders are a few lines:

```python no-run
from sentence_transformers import SentenceTransformer         # downloads a model on first use
model = SentenceTransformer("all-MiniLM-L6-v2")
scores = model.encode(["How much holiday do I get?"]) @ model.encode(["24 days of paid leave.", "Report lost laptops."]).T
print(scores)
```

Use the same model for passages and questions, follow its instructions about prefixes, and re-embed everything when you change model.

## Practise

<details><summary>Why is a bi-encoder fast over millions of passages?</summary>
Their vectors are computed in advance; only the question is encoded at query time.
</details>

## Key terms

* **Hard negative:** a wrong passage that looks right, especially useful in training.
