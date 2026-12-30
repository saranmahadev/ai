A larger vocabulary means shorter sequences but a bigger embedding table and rarer tokens. A smaller one means the reverse.

**You need:** [[Byte Pair Encoding]].

## What is being traded

Every entry in the vocabulary costs a row in the table and needs enough examples to be learned. Every entry that is missing costs extra tokens wherever that text appears.

## Measure the trade-off

```python
from collections import Counter

corpus = """the cat sat on the mat . the dog sat on the log . a cat and a dog are friends .
the dogs chased the cats and the cats hid . running , jumping and sleeping are things cats do .
the lower the newer , the newest the widest . low lower lowest new newer newest wide wider widest ."""

def pair_counts(words):
    pairs = Counter()
    for symbols, n in words.items():
        for a, b in zip(symbols, symbols[1:]):
            pairs[a, b] += n
    return pairs

def merge(symbols, pair):
    out, i = [], 0
    while i < len(symbols):
        if symbols[i:i + 2] == pair:
            out.append(pair[0] + pair[1])
            i += 2
        else:
            out.append(symbols[i])
            i += 1
    return tuple(out)

def train_bpe(text, merges):
    words = Counter(tuple(w) + ("_",) for w in text.split())     # "_" marks the end of a word
    rules = []
    for _ in range(merges):
        pairs = pair_counts(words)
        if not pairs:
            break
        best = max(pairs, key=lambda p: (pairs[p], p))           # ties broken the same way every time
        rules.append(best)
        words = Counter({merge(s, best): n for s, n in words.items()})
    return rules

def encode(word, rules):
    symbols = tuple(word) + ("_",)
    for rule in rules:                                           # apply merges in the order learned
        symbols = merge(symbols, rule)
    return list(symbols)

text = corpus.split()
for merges in (0, 10, 40, 100):
    rules = train_bpe(corpus, merges)
    tokens = [t for w in text for t in encode(w, rules)]
    vocabulary = len(set(tokens))
    print(f"{merges:3} merges: {len(tokens):4} tokens for {len(text)} words, {vocabulary:3} distinct,"
          f" {sum(1 for t, n in Counter(tokens).items() if n == 1):2} seen only once")
```

```output
  0 merges:  276 tokens for 62 words,  22 distinct,  2 seen only once
 10 merges:  193 tokens for 62 words,  31 distinct,  3 seen only once
 40 merges:  103 tokens for 62 words,  48 distinct, 20 seen only once
100 merges:   62 tokens for 62 words,  31 distinct, 16 seen only once
```

Fewer tokens means less computation per text: attention cost grows with the square of the length.

## The other side

```python
width = 4096
for size in (8_000, 32_000, 128_000):
    print(f"vocabulary {size:7,}: embedding table {size * width / 1e6:5.0f} million parameters")
```

```output
vocabulary   8,000: embedding table    33 million parameters
vocabulary  32,000: embedding table   131 million parameters
vocabulary 128,000: embedding table   524 million parameters
```

Rare tokens are seen too seldom to be learned well. Under-trained tokens can make models behave strangely ([Land and Bartolo, 2024](https://arxiv.org/abs/2405.05417)).

## Reading both tables

In the tiny corpus, 100 merges give one token per word, and 16 of the 31 distinct tokens are then seen only once, too few to learn anything about them. At 40 merges there are more tokens per word and they are shared more. The second table is the cost of rows: a 128,000-word table of this width holds about half a billion parameters before the model has any layers.

## Out-of-vocabulary

Word-level vocabularies need an "unknown" token, losing information. Subword and byte-level schemes avoid it at the price of longer sequences for unusual text. Current large models commonly use vocabularies from about 32,000 to a few hundred thousand.

## Practise

<details><summary>Who pays most for a small vocabulary?</summary>
Text unlike the training data: other languages, code, names. It splits into many pieces, costing more and filling the context sooner.
</details>

## Key terms

* **Out-of-vocabulary:** a string with no token of its own.
