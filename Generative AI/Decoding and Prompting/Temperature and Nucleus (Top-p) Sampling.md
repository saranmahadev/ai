Sampling picks the next token at random, in proportion to its probability. **Temperature** and **top-p** shape how adventurous that is.

**You need:** [[Greedy and Beam Search Decoding]] and [[Softmax and Cross-Entropy in Practice]].

## Why sample at all

Always taking the top token gives one answer per prompt and often circles back on itself. Drawing according to the probabilities gives variety, at the risk of occasionally drawing something poor.

## Temperature

Divide the logits by T before the softmax:

```python
import numpy as np
words = ["mat", "sofa", "floor", "roof", "piano", "moon"]
logits = np.array([4.0, 3.2, 3.0, 1.5, 0.5, -1.0])

def distribution(temperature):
    e = np.exp((logits - logits.max()) / temperature)
    return e / e.sum()

for t in (0.2, 0.7, 1.0, 2.0):
    print(f"T = {t}: ", "  ".join(f"{w} {p:.2f}" for w, p in zip(words, distribution(t))))
```

```output
T = 0.2:  mat 0.98  sofa 0.02  floor 0.01  roof 0.00  piano 0.00  moon 0.00
T = 0.7:  mat 0.63  sofa 0.20  floor 0.15  roof 0.02  piano 0.00  moon 0.00
T = 1.0:  mat 0.52  sofa 0.23  floor 0.19  roof 0.04  piano 0.02  moon 0.00
T = 2.0:  mat 0.35  sofa 0.24  floor 0.22  roof 0.10  piano 0.06  moon 0.03
```

Low T approaches greedy; high T flattens towards uniform.

## Cutting off the tail

Even small probabilities add up, and one bad token can derail the text. **Top-k** keeps the k best; **top-p** keeps the smallest set whose probability reaches p:

```python
def nucleus(p, top_p):
    order = np.argsort(p)[::-1]
    keep = order[:np.searchsorted(np.cumsum(p[order]), top_p) + 1]
    out = np.zeros_like(p)
    out[keep] = p[keep]
    return out / out.sum()

for t in (0.7, 1.0, 2.0):
    kept = nucleus(distribution(t), 0.9)
    print(f"T = {t}, top-p 0.9 keeps:", [w for w, p in zip(words, kept) if p > 0])
```

```output
T = 0.7, top-p 0.9 keeps: ['mat', 'sofa', 'floor']
T = 1.0, top-p 0.9 keeps: ['mat', 'sofa', 'floor']
T = 2.0, top-p 0.9 keeps: ['mat', 'sofa', 'floor', 'roof']
```

Unlike top-k, the number kept **adapts**: few when the model is sure, many when it is not.

```bench
id: temp-topp-sampling
title: Shape the distribution
fallback: Change temperature and top-p and see which tokens remain.
```

## Reading both tables

Temperature does not change the **order** of the words, only how far apart their shares are: "mat" holds 0.98 at T = 0.2 and 0.35 at T = 2. Top-p then removes the tail. At T = 2 the set grows to include "roof", because more words are needed to make up 0.9. "Piano" and "moon" are never chosen under this cut, although temperature alone would give them a chance.

## Choosing

Use low temperature for extraction, code and facts; higher for brainstorming. Temperature 0 means greedy, though hosted services may still not be perfectly repeatable.

## Practise

<details><summary>Does a lower temperature make an answer more truthful?</summary>
No. It makes the model's favourite answer more likely, whether or not that is correct.
</details>

## Key terms

* **Nucleus:** the smallest set of tokens whose probability reaches p.
