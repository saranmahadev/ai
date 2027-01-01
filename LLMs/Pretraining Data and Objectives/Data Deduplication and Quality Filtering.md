The web repeats itself. Training on copies wastes compute and encourages memorisation.

**You need:** [[Pretraining Corpora and Data Curation]] and [[n-gram Overlap Metrics (BLEU and ROUGE)]].

## Why exact matching is not enough

The same article is republished with a new header, a different date or one edited sentence. Byte-for-byte comparison calls these different. Shingles overlap heavily when most of the text is the same, and hardly at all for unrelated text.

## Near-copies

Describe a document by its set of word triples (**shingles**) and compare sets:

$$J(A,B) = \frac{|A \cap B|}{|A \cup B|}$$

```python
def shingles(text, n=3):
    w = text.lower().split()
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}

a = "the quick brown fox jumps over the lazy dog near the river bank today"
b = "the quick brown fox jumps over the lazy dog near the river bank yesterday"
c = "stock markets fell sharply on monday as investors weighed new data"
jaccard = lambda x, y: len(shingles(x) & shingles(y)) / len(shingles(x) | shingles(y))
print(f"a and b: {jaccard(a, b):.2f}    a and c: {jaccard(a, c):.2f}")
```

```output
a and b: 0.85    a and c: 0.00
```

```bench
id: dedup-jaccard
title: How alike
fallback: Edit two sentences and watch their overlap score.
```

## At scale: MinHash

Comparing every pair of billions of documents is impossible. **MinHash** keeps a short signature per document; the fraction of matching entries estimates J:

```python
import hashlib
def signature(text, size=200):
    return [min(int(hashlib.md5(f"{seed}{s}".encode()).hexdigest()[:8], 16) for s in shingles(text)) for seed in range(size)]

sa, sb = signature(a), signature(b)
print(f"estimated from signatures: {sum(x == y for x, y in zip(sa, sb)) / len(sa):.2f}")
```

```output
estimated from signatures: 0.84
```

Similar signatures are then grouped by hashing, so only likely pairs are compared. [Lee and others (2021)](https://arxiv.org/abs/2107.06499) found that deduplication reduces memorised output and improves models.

## How the signature works

Here is why that works. Apply a random hash function to every shingle in a document and keep the smallest value. Two documents share that smallest value with probability exactly equal to their Jaccard similarity J, because the winner is equally likely to be any shingle in the union, and they agree only if it is one they share. Repeating with many hash functions and counting agreements therefore estimates J: here 0.84 against a true 0.85.

## Practise

<details><summary>Should a famous quotation that appears everywhere be removed entirely?</summary>
No. Deduplication keeps one copy rather than none.
</details>

## Key terms

* **Shingle:** a short run of consecutive words.
