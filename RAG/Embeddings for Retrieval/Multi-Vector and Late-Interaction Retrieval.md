Instead of one vector per passage, keep **one per token**, and compare them only at query time. This is **late interaction**, as in [ColBERT](https://arxiv.org/abs/2004.12832).

**You need:** [[Bi-Encoders and Dense Embeddings]] and [[Cross-Encoders and Re-Rankers]].

## The middle way

A single vector must blur everything a passage says into one point. Late interaction keeps a vector per token, so a rare and important word keeps its own representation and can match its counterpart in the question.

## MaxSim

For each question token take its best-matching passage token, then add up:

```python
import numpy as np
v = {"refund": [1, 0, 0], "deadline": [0, 1, 0], "shipping": [0, 0, 1], "policy": [.3, .3, .3]}
unit = lambda x: np.array(x, float) / np.linalg.norm(x)
matrix = lambda words: np.array([unit(v[w]) for w in words.split()])

query = matrix("refund deadline")
for passage in ("refund deadline shipping shipping shipping shipping", "policy policy policy"):
    p = matrix(passage)
    one = unit(query.mean(0)) @ unit(p.mean(0))
    maxsim = (query @ p.T).max(1).sum() / len(query)
    print(f"{passage[:30]:30} one-vector {one:.2f}   MaxSim {maxsim:.2f}")
```

```output
refund deadline shipping shipp one-vector 0.33   MaxSim 1.00
policy policy policy           one-vector 0.82   MaxSim 0.58
```

Averaging lets filler drown the match and prefers the vague passage; MaxSim finds the exact words wherever they are.

```bench
id: multi-vector-maxsim
title: Token by token
fallback: Change the passage and compare single-vector and MaxSim scores.
```

## Reading the two scores

The first passage contains both query words plus four of "shipping". Averaged into one vector, "shipping" dominates and the score drops to 0.33, below the vague "policy" passage at 0.82. MaxSim lets each query word pick its best partner: both find an exact match, giving 1.00. The filler is simply never chosen. The same property is a weakness too: MaxSim rewards a passage that mentions every query word, even if they are unrelated to each other there.

## The price

Storage grows with the number of tokens, often a hundredfold before compression. Passages are still encoded in advance, unlike a cross-encoder.

## Practise

<details><summary>Where does it sit between bi-encoders and cross-encoders?</summary>
Between: finer matching than one vector, much cheaper than reading each pair jointly.
</details>

## Key terms

* **Late interaction:** encoding separately, comparing token by token afterwards.
