**Sparse** retrieval matches **words**. It is old, fast, needs no training and is still very hard to beat on names, codes and exact phrases.

**You need:** [[Anatomy of a RAG Pipeline]].

## Why "sparse"

Each passage is represented by one number per word in the vocabulary, almost all zero. An **inverted index** lists, for every word, the passages containing it, so a query only touches passages that share a word with it. That is why it stays fast over very large collections.

## Step 1: count, weighted by rarity

A word that appears in a passage matters more if it is **rare** across passages. TF-IDF multiplies the term's frequency by its inverse document frequency:

$$\text{tf-idf}(t,d) = f_{t,d} \cdot \log\frac{N}{df_t}$$

Two flaws: ten repetitions count ten times, and long passages win just by containing more words.

## Step 2: BM25 fixes both

$$\text{score}(q,d) = \sum_{t \in q} \text{idf}(t)\; \frac{f_{t,d}\,(k_1+1)}{f_{t,d} + k_1\big(1 - b + b\,\frac{|d|}{\text{avgdl}}\big)}$$

* **k₁** makes repetition **saturate**.
* **b** penalises passages longer than average.

```python
def part(f, length_ratio, k1=1.5, b=0.75):
    return f * (k1 + 1) / (f + k1 * (1 - b + b * length_ratio))

print("occurrences:", {f: round(part(f, 1), 2) for f in (1, 2, 5, 20)})
print("one occurrence, by length:", {r: round(part(1, r), 2) for r in (0.5, 1, 2, 4)})
```

```output
occurrences: {1: 1.0, 2: 1.43, 5: 1.92, 20: 2.33}
one occurrence, by length: {0.5: 1.29, 1: 1.0, 2: 0.69, 4: 0.43}
```

Going from five occurrences to twenty adds less than going from one to two.

## Reading the curves

With the usual settings, one occurrence scores 1.0, two 1.43 and twenty only 2.33: each repeat is worth less, so stuffing a word in does not pay. For length, the same single occurrence scores 1.29 in a passage half the average length and 0.43 in one four times the average. A match in a short passage is stronger evidence that the passage is **about** that word. k₁ around 1.2 to 2 and b around 0.75 are common starting points; tune them on your questions.

## On the handbook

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

print(ranked("How many days of paid leave do I get?"))
print(ranked("lost laptop"))
print(ranked("holiday allowance"))
```

```output
[('leave', 4.43), ('parental', 2.41), ('expenses', 0.69)]
[('laptop', 1.66)]
[]
```

The last returns **nothing**: the handbook says "leave", not "holiday". That is the limit of matching words.

## One score, taken apart

```python
query = "How many days of paid leave do I get?"
for name in ("leave", "parental"):
    counts, length = D[name], sum(D[name].values())
    print(f"{name}  ({length} words, average {avgdl:.1f})")
    for term in tokens(query):
        df = sum(term in c for c in D.values())
        idf = math.log((N - df + 0.5) / (df + 0.5) + 1)
        f = counts[term]
        if f:
            print(f"   {term:5} in {df} of {N} passages: rarity {idf:.2f} x repetition and length {part(f, length / avgdl):.2f} = {idf * part(f, length / avgdl):.2f}")
```

```output
leave  (16 words, average 11.8)
   days  in 3 of 6 passages: rarity 0.69 x repetition and length 1.28 = 0.89
   paid  in 2 of 6 passages: rarity 1.03 x repetition and length 0.86 = 0.89
   leave in 2 of 6 passages: rarity 1.03 x repetition and length 1.28 = 1.32
   get   in 1 of 6 passages: rarity 1.54 x repetition and length 0.86 = 1.33
parental  (8 words, average 11.8)
   paid  in 2 of 6 passages: rarity 1.03 x repetition and length 1.17 = 1.21
   leave in 2 of 6 passages: rarity 1.03 x repetition and length 1.17 = 1.21
```

The total for each passage is the sum of its lines. A query word the passage lacks adds nothing. The leave passage wins mostly by matching more of the question's words; "days" and "leave" are spread over several passages, so each is worth less than a rarer word. When a ranking surprises you, print this table before changing k₁ or b: the cause is usually the word splitting or a missing word, not the constants.

## Where it fails

* **Different words, same meaning:** "holiday" against "leave", as above.
* **Word forms:** without stemming, "laptop" does not match "laptops". The query "lost laptop" found its passage through "lost" alone, since the passage says "laptops".
* **Negation and order:** the passage is a bag of counted words, so "approval needed" and "no approval needed" look almost alike.

The first is what [[Dense Retrieval]] addresses, and combining the two is [[Hybrid Retrieval Fusion]].

## Practise

<details><summary>Why is BM25 good at part numbers?</summary>
A rare exact token gets a high weight, with no need to understand it.
</details>

## Key terms

* **Sparse vector:** one entry per vocabulary word, almost all zero.
