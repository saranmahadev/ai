Other tokenizers choose pieces differently. **WordPiece** merges the pair that co-occurs more than chance predicts, and **SentencePiece** works on raw text, without assuming that spaces separate words.

**You need:** [[Byte Pair Encoding]].

## What the score favours

Raw counts favour pairs made of very common symbols, which would be adjacent often just by chance. Dividing by the separate counts asks instead: do these two appear together **more than their frequencies predict**?

## WordPiece: a different score

$$\text{score}(a,b) = \frac{\text{count}(ab)}{\text{count}(a)\,\text{count}(b)}$$

```python
from collections import Counter
words = Counter({"hug": 10, "pug": 5, "pun": 12, "bun": 4, "hugs": 5})
split = {w: [w[0]] + ["##" + c for c in w[1:]] for w in words}      # ## marks a continuation
single, pairs = Counter(), Counter()
for w, n in words.items():
    for s in split[w]:
        single[s] += n
    for a, b in zip(split[w], split[w][1:]):
        pairs[a, b] += n

print("BPE would merge first:      ", max(pairs, key=pairs.get), pairs[max(pairs, key=pairs.get)], "occurrences")
best = max(pairs, key=lambda p: pairs[p] / (single[p[0]] * single[p[1]]))
print("WordPiece would merge first:", best, pairs[best], "occurrences")
```

```output
BPE would merge first:       ('##u', '##g') 20 occurrences
WordPiece would merge first: ('##g', '##s') 5 occurrences
```

Encoding with WordPiece takes the **longest matching piece** first; a word with no valid split becomes `[UNK]`. BERT uses it.

## Reading the comparison

BPE picks "##u ##g" for occurring 20 times. WordPiece picks "##g ##s", only 5 times, because "##s" rarely appears anywhere else, so the two are strongly tied. The unigram method works in the opposite direction from both: start with many pieces and remove those that help least, then split each word in the most probable way.

## The unigram alternative

Give every piece a probability and pick the most probable split, found by dynamic programming:

```python
import math
prob = {"un": .08, "related": .02, "rel": .03, "ated": .04, "unrel": .001, "u": .02, "n": .03,
        "r": .02, "e": .05, "l": .02, "a": .04, "t": .04, "d": .03}

def best_split(word):
    score, back = [0.0] + [-math.inf] * len(word), [0] * (len(word) + 1)
    for end in range(1, len(word) + 1):
        for start in range(end):
            piece = word[start:end]
            if piece in prob and score[start] + math.log(prob[piece]) > score[end]:
                score[end], back[end] = score[start] + math.log(prob[piece]), start
    out, i = [], len(word)
    while i:
        out.append(word[back[i]:i])
        i = back[i]
    return out[::-1]

print(best_split("unrelated"))
```

```output
['un', 'related']
```

**SentencePiece** is a library that treats the space as an ordinary symbol (▁) and can train either BPE or unigram, so it suits languages written without spaces ([Kudo and Richardson, 2018](https://arxiv.org/abs/1808.06226); [unigram, 2018](https://arxiv.org/abs/1804.10959)).

## Practise

<details><summary>Why does WordPiece's score favour rare pairs that always occur together?</summary>
Dividing by the parts' counts rewards pairs whose parts seldom appear apart.
</details>

## Key terms

* **Unigram language model:** pieces chosen as if each were drawn independently.
