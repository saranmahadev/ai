Every quirk in the last three lessons — words that split oddly, a model that cannot count letters, text in some languages costing three times as much — comes from the same place: a tokenizer, fitted to one corpus and then frozen for the life of the model. What if there were no tokenizer at all?

**You need:** [[Byte Pair Encoding]] and [[Vocabulary Size and Out-of-Vocabulary Trade-offs]].

## The obvious idea, and its bill

Feed the model raw bytes. The vocabulary is 256 entries, every string in every language is representable, nothing is ever out of vocabulary, and spelling is visible because letters are.

The bill is length. Attention cost grows with the square of the sequence, so a text three times longer costs nine times as much to attend over.

```python
samples = {"English": ("The quick brown fox jumps over the lazy dog.", 10),
           "German": ("Donaudampfschifffahrtsgesellschaftskapitän fährt.", 15),
           "Hindi": ("तेज़ भूरी लोमड़ी आलसी कुत्ते के ऊपर कूदती है।", 58),
           "code": ("for i in range(n): total += weights[i] * x[i]", 17)}
print("one sentence   tokens   bytes   bytes are longer by   tokens, against English")
for name, (text, tokens) in samples.items():
    b = len(text.encode())
    print(f"{name:12} {tokens:8} {b:7} {b / tokens:20.1f}× {tokens / 10:21.1f}×")
```

```output
one sentence   tokens   bytes   bytes are longer by   tokens, against English
English            10      44                  4.4×                   1.0×
German             15      51                  3.4×                   1.5×
Hindi              58     119                  2.1×                   5.8×
code               17      45                  2.6×                   1.7×
```

The token counts are typical of a tokenizer built mainly for English. Read the table in two directions.

Down the last column: with a tokenizer, the same sentence costs the Hindi speaker nearly six times as many tokens as the English one, and therefore six times the money and six times the context. That is the unfairness.

Across the middle: going byte-level lengthens English by 4.4 and Hindi by only 2.1, because those bytes were already being split finely. So byte models do not make everyone equal, and they do narrow the gap from about 6× to the ratio of the byte counts, 2.7×. English pays most of the cost of the change.

Early byte models, such as ByT5 ([Xue and others, 2021](https://arxiv.org/abs/2105.13626)), took this deal: more robust to noise and spelling, competitive on short texts, slow on long ones.

## Letting the model choose where to cut

The better answer is not "no segmentation" but "segmentation that is learned, and can change with the text". Use a small model to read the bytes, and cut a new piece wherever the **next byte is hard to predict**. Predictable runs stay together; surprising places start a new piece.

```python
import numpy as np
text = "the cat sat on the mat. the catastrophe"
surprise = {c: 0.2 for c in "aeioun tsh"}                           # common letters are easy to guess
def pieces(text, threshold=0.5):
    out, current = [], ""
    for i, c in enumerate(text):
        s = surprise.get(c, 1.0)
        if s > threshold and current:
            out.append(current); current = ""
        current += c
    return out + [current]
p = pieces(text)
print(p)
print(f"{len(text)} bytes → {len(p)} pieces, {len(text) / len(p):.1f} bytes each")
```

```output
['the ', 'cat sat on the ', 'mat', '. the ', 'catast', 'ro', 'phe']
39 bytes → 7 pieces, 5.6 bytes each
```

The rule is crude here and the principle is the one that matters: the boundaries follow the **content**, not a fixed table. A rare name gets fine-grained attention; a common phrase is swallowed whole. Large versions of this train the boundary model jointly and reach token-level efficiency while keeping byte-level robustness ([Pagnoni and others, 2024](https://arxiv.org/abs/2412.09871)).

## What you gain by giving up the table

* **No unfair vocabulary.** No language is penalised for being absent from the corpus the tokenizer was fitted on.
* **Spelling is visible.** Counting letters, rhyming, handling typos and mangled text all become ordinary.
* **Nothing to freeze.** A new domain does not need a new tokenizer and therefore a new model.
* **No glitch tokens.** Entries that appear in the vocabulary but almost never in training produce strange behaviour; with 256 bytes, every entry is common.

## What you give up

* **Length,** and therefore cost, unless the learned grouping earns it back.
* **A simple mental model.** "How many tokens is this?" stops having a fixed answer, which complicates pricing and context budgeting.
* **Maturity.** Tokenizer-based models have had far more engineering effort poured into them.

Most production models today still use a tokenizer. The direction of travel is towards letting the model decide where the boundaries are, and the reasons are the ones above.

## Practise

<details><summary>Why is a byte model automatically able to handle an emoji it has never seen?</summary>
An emoji is a sequence of bytes, and every byte is in the vocabulary. A word-piece tokenizer would need an entry for it, or would fall back to fragments.
</details>

<details><summary>Your byte model is slow on long documents. What is the first thing to try?</summary>
Group bytes into larger pieces, learned or rule-based, so that the attention runs over far fewer positions.
</details>

## Key terms

* **Byte-level model:** one whose vocabulary is the 256 byte values.
* **Dynamic patching:** grouping bytes into pieces whose boundaries depend on the text.
