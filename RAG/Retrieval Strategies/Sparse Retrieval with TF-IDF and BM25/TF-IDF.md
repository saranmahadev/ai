Two passages each share one word with your question. One shares "policy", which is everywhere. The other shares "laptop", which is almost nowhere. The second is the better match, and **TF-IDF** is the simple formula that says so.

**You need:** [[Sparse Retrieval with TF-IDF and BM25]] and [[Logarithms]].

## Two reasons for a word to count

* **Term frequency (TF):** the more often a passage uses the word, the more it is about it.
* **Inverse document frequency (IDF):** the fewer passages use the word at all, the more it tells you.

Multiply them, and add up over the words of the question:

$$\text{tf-idf}(t,d) = f_{t,d} \cdot \log\frac{N}{df_t}$$

with N passages in total, of which df contain the word.

Why the logarithm? Without it, a word in 1 of a million passages would count a thousand times as much as one in 1,000 of a million, and a single odd word would decide everything. With it, the first counts twice as much. That is closer to how informative it really is ([[Surprise and Information]] makes this exact).

## On a small handbook

```python
import re, math
from collections import Counter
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
D = {name: Counter(tokens(text)) for name, text in docs.items()}
N = len(D)

def idf(word):
    return math.log(N / sum(word in c for c in D.values()))

for word in ("days", "paid", "laptops"):
    print(f"{word:8} in {sum(word in c for c in D.values())} of {N} passages, weight {idf(word):.2f}")

def search(query):
    score = {n: sum(c[t] * idf(t) for t in tokens(query) if c[t]) for n, c in D.items()}
    return [(n, round(s, 2)) for n, s in sorted(score.items(), key=lambda x: -x[1])[:3] if s > 0]

print(search("How many days of paid leave do I get?"))
```

```output
days     in 3 of 6 passages, weight 0.69
paid     in 2 of 6 passages, weight 1.10
laptops  in 1 of 6 passages, weight 1.79
[('leave', 6.47), ('parental', 2.2), ('remote', 0.69)]
```

"Days" is in half the passages and counts for little. "Laptops" is in one and counts for a lot. The question about leave finds the right passage.

Nobody wrote a list of important words. Importance was **read off the collection**, and it will be different in another one: in a shop that sells laptops, "laptop" tells you nothing. A word found in every passage gets log 1 = 0 and drops out by itself.

## Two flaws

```python
D["spam"] = Counter(tokens("leave " * 10 + "buy cheap watches"))
D["long"] = Counter(tokens(" ".join(docs.values()) * 2))
N = len(D)
print(search("paid leave"))
```

```output
[('long', 8.08), ('spam', 6.93), ('leave', 2.37)]
```

Two new passages have taken over, and neither deserves it.

* The first says "leave" ten times and has nothing else to say. TF counts the tenth time as much as the first.
* The second is everything pasted together twice. Long passages contain more of every word, so they match every question a little better.

[[BM25]] repairs both, and is what you should use. TF-IDF is worth knowing because the idea of weighting by rarity is behind it, and because TF-IDF vectors are still a quick, solid start for sorting texts into categories ([[Text Classification with Naive Bayes]]).

The rarity weight is from Karen Spärck Jones, [1972](https://doi.org/10.1108/eb026526).

## Practise

<details><summary>A word appears in every passage. What is its IDF, and what does that mean?</summary>
log(N/N) = 0. It cannot help tell passages apart, so it is ignored.
</details>

<details><summary>You add 10,000 passages about holidays to the collection. What happens to the weight of "leave"?</summary>
It falls, in every passage. Weights depend on the whole collection, so they must be refreshed as it grows.
</details>

## Key terms

* **Term frequency:** how often a word occurs in a passage.
* **Inverse document frequency:** a weight that grows as fewer passages contain the word.
