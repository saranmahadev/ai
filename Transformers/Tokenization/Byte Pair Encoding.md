Models read **tokens**, not characters or words. **Byte pair encoding (BPE)** builds a vocabulary of useful chunks by repeatedly joining the most frequent neighbouring pair.

**You need:** [[Vector Operations]].

## Why not words or letters

With whole words as units, any word not in the list cannot be represented, and the list would be enormous. With single letters, sequences become very long and the model must relearn every word from spelling. Frequent chunks sit between the two.

## The algorithm

1. Split every word into characters.
2. Count all neighbouring pairs across the text.
3. Merge the most frequent pair into a new symbol.
4. Repeat until the vocabulary is the size you want.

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

rules = train_bpe(corpus, 60)
print("first merges:", ["".join(r) for r in rules[:8]])
for word in ("lowest", "cats", "widely", "catdog", "zebra"):
    print(f"{word:7} → {encode(word, rules)}")
```

```output
first merges: ['e_', 'th', 'the_', 't_', 'we', '._', 's_', 'g_']
lowest  → ['lo', 'west_']
cats    → ['cats_']
widely  → ['wide', 'l', 'y', '_']
catdog  → ['ca', 't', 'dog_']
zebra   → ['z', 'e', 'b', 'r', 'a_']
```

Frequent words become one token, rarer ones split into familiar pieces, and unseen words still encode, falling back to characters.

```bench
id: bpe-merges
title: Merge by merge
fallback: Step through the merges of a small text and watch tokens grow.
```

## Reading the merges

The first merges are the commonest pairs: the end-of-word marker after "e", then "th", then "the". No one told the algorithm about English; frequency did. "Lowest" comes out as "lo" + "west", not at the boundary a linguist would pick. "Zebra" was never seen and falls back to letters, which still works and costs five tokens.

## Bytes and spaces

Real tokenizers often start from **bytes**, so that any text in any language can be represented, and attach the space to the following word:

```python
for text in ("hello", "héllo", "こんにちは", "🙂"):
    print(f"{text!r:12} {len(text)} characters, {len(text.encode('utf-8')):2} bytes")
```

```output
'hello'      5 characters,  5 bytes
'héllo'      5 characters,  6 bytes
'こんにちは'      5 characters, 15 bytes
'🙂'          1 characters,  4 bytes
```

Before any merges, non-Latin scripts cost more symbols. A tokenizer trained mostly on English keeps that gap, so the same sentence can cost several times more tokens in another language.

## Quirks that follow

* The model does not see letters, which is why spelling and letter-counting tasks can be hard.
* "word" and " word" are different tokens.
* Numbers may split unevenly, which affects arithmetic.
* A tokenizer is fixed with the model: changing it means retraining.

Source: Sennrich, Haddow and Birch, [Neural machine translation of rare words with subword units](https://arxiv.org/abs/1508.07909) (2015). Byte-level BPE was used in GPT-2.

## Practise

<details><summary>Why can BPE never meet an unknown word, when it starts from bytes?</summary>
Every string is a sequence of bytes, and every byte is in the vocabulary.
</details>

## Key terms

* **Token:** one unit of the vocabulary.
* **Merge rule:** a pair of symbols joined into one.
