A language model gives probabilities for the next token. **Decoding** is the rule that turns them into text.

**You need:** [[Decoder-Only Architectures]] and [[Softmax and Cross-Entropy in Practice]].

## Why the choice is hard

The probability of a sentence is the product of the probabilities of its words, each given those before. The best sentence need not start with the best word, and there are far too many sentences to check them all.

## Greedy: take the best each time

```python
import numpy as np

# A tiny "language model": the probabilities of the next word, given the last word.
MODEL = {
    "<s>":   {"the": 0.6, "a": 0.4},
    "the":   {"cat": 0.3, "dog": 0.3, "old": 0.25, "end": 0.15},
    "a":     {"wizard": 0.9, "cat": 0.1},
    "old":   {"cat": 0.5, "dog": 0.5},
    "cat":   {"sat": 0.4, "ran": 0.35, "slept": 0.25},
    "dog":   {"sat": 0.35, "ran": 0.45, "slept": 0.2},
    "wizard": {"vanished": 0.95, "sat": 0.05},
    "sat":   {".": 1.0}, "ran": {".": 1.0}, "slept": {".": 1.0}, "vanished": {".": 1.0}, "end": {".": 1.0},
}

def probability(words):
    p, last = 1.0, "<s>"
    for w in words:
        p *= MODEL[last][w]
        last = w
    return p

def greedy():
    words, last = [], "<s>"
    while last != ".":
        last = max(MODEL[last], key=MODEL[last].get)
        words.append(last)
    return words

def beam(width):
    beams = [([], 1.0)]
    while any(not w or w[-1] != "." for w, _ in beams):
        grown = []
        for words, p in beams:
            if words and words[-1] == ".":
                grown.append((words, p))
                continue
            last = words[-1] if words else "<s>"
            grown += [(words + [w], p * q) for w, q in MODEL[last].items()]
        beams = sorted(grown, key=lambda b: -b[1])[:width]
    return beams

print("greedy:", " ".join(greedy()), f" p = {probability(greedy()):.3f}")
for width in (2, 3):
    words, p = beam(width)[0]
    print(f"beam {width}:", " ".join(words), f" p = {p:.3f}")
```

```output
greedy: the cat sat .  p = 0.072
beam 2: a wizard vanished .  p = 0.342
beam 3: a wizard vanished .  p = 0.342
```

Greedy starts with "the", the likelier first word, and misses a far more probable sentence beginning with "a". **Beam search** keeps several partial sentences alive and finds it.

![Greedy follows the best first step; a sequence starting with the second best is more probable overall.](_figures/beam.svg)

```bench
id: decode-greedy-beam
title: Two search rules
fallback: Change the beam width and compare the sequences found.
```

## Reading the three results

Greedy reaches 0.072. Keeping two candidates already finds 0.342, nearly five times more probable, and a third adds nothing here. Beam search is still a shortcut: a sentence whose opening falls outside the kept few is never seen. Wider beams cost more and, in open-ended text, tend to find blander sentences.

## Where each fits

Beam search suits tasks with a narrow range of right answers, such as translation and transcription. For open-ended writing the most probable text is often dull and repetitive ([Holtzman and others, 2019](https://arxiv.org/abs/1904.09751)), so chat systems **sample** instead.

Comparing sequences of different lengths needs a **length normalisation**, since every extra token multiplies in another number below one.

## Practise

<details><summary>Is beam search guaranteed to find the most probable sequence?</summary>
No. A sequence can be dropped early and turn out best later. Only an exhaustive search is certain.
</details>

## Key terms

* **Beam width:** the number of partial sequences kept.
