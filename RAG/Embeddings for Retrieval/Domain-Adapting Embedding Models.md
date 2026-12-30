A general embedding model may not know that in your company "PTO", "leave" and "time off" mean one thing.

**You need:** [[Bi-Encoders and Dense Embeddings]] and [[Continued Pretraining and Domain Adaptation]].

## Why general models miss it

An encoder knows the words and pairings it was trained on. Internal project names, product codes and abbreviations were rare or absent, or meant something else: "PL" might be "profit and loss" to the model and "paid leave" to your staff.

## Teach it your jargon

Same tiny retriever as before. Staff say "WFH" and "PL", which it has never seen:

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

general = train(E, [(f"{a[0]} {a[1]}", t) for t, a in enumerate(asks)] + [(a[2], t) for t, a in enumerate(asks)])

jargon = [("pl", 0), ("asset", 1), ("perdiem", 2), ("mat", 3)]
for w, _ in jargon:                                                  # new words get new vectors
    row[w] = len(row)
general = np.vstack([general, rng.normal(0, 0.1, (len(jargon), 16))])

tests = [(f"{w} {asks[t][0]}", t) for w, t in jargon]
alone = [(w, t) for w, t in jargon]
print(f"before adapting: jargon alone {score(general, alone)}/4")
adapted = train(general, alone, steps=100)
print(f"after adapting:  jargon alone {score(adapted, alone)}/4, mixed with known words {score(adapted, tests)}/4")
old = [(f"{a[1]} {a[2]}", t) for t, a in enumerate(asks)]
print(f"earlier questions still matched: {score(adapted, old)}/4")
```

```output
before adapting: jargon alone 0/4
after adapting:  jargon alone 4/4, mixed with known words 4/4
earlier questions still matched: 4/4
```

## Reading the run

Before adapting, each jargon word has a random vector, so none finds its passage. A hundred steps on four pairs fix that, and the earlier questions still work, partly because the training touched only the few words involved and the passage words.

With a real model every weight is shared, so fine-tuning **can** damage general ability, especially with little data or many steps. Hold out both domain questions and general ones, and compare before and after.

## With real models

1. Collect question–passage pairs from search logs or support tickets; or have a model **write** questions for your passages, then filter them.
2. Add hard negatives.
3. Fine-tune briefly, and compare recall on a **held-out** set.

Then re-embed the whole index. Try hybrid search and better chunking first: they are cheaper.

## Practise

<details><summary>Why test on general questions too?</summary>
To catch forgetting.
</details>

## Key terms

* **Domain adaptation:** specialising a model to your vocabulary and documents.
