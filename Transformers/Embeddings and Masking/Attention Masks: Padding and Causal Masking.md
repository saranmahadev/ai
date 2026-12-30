A **mask** says which positions each position may look at. It is applied to the attention scores before the softmax.

**You need:** [[Encoder-Decoder Architectures with Attention]].

## Two reasons to hide

* **Padding:** sequences in a batch are padded to equal length, and the padding must not be attended to.
* **Causal:** when predicting the next token, a position must not see the future.

## In code, with a batch

```python
import numpy as np
np.set_printoptions(linewidth=100)

lengths = np.array([4, 2])                       # two sequences, padded to 4
T = 4
padding = np.arange(T)[None, :] < lengths[:, None]            # (batch, T): True for real tokens
causal = np.tril(np.ones((T, T), dtype=bool))                 # (T, T): own and earlier positions
allowed = causal[None] & padding[:, None, :]                  # (batch, T, T)
print("sequence 2 may look at (1 = yes):")
print(allowed[1].astype(int))

scores = np.zeros((2, T, T))
scores = np.where(allowed, scores, -np.inf)                   # hide BEFORE the softmax
weights = np.exp(scores) / np.exp(scores).sum(-1, keepdims=True)
print("attention weights:")
print(np.round(weights[1], 2))
```

```output
sequence 2 may look at (1 = yes):
[[1 0 0 0]
 [1 1 0 0]
 [1 1 0 0]
 [1 1 0 0]]
attention weights:
[[1.  0.  0.  0. ]
 [0.5 0.5 0.  0. ]
 [0.5 0.5 0.  0. ]
 [0.5 0.5 0.  0. ]]
```

```bench
id: attention-masks
title: Choose what can be seen
fallback: Switch between causal and padding masks and see which attention weights remain.
```

Setting a score to −∞ gives it weight exactly zero, and the rest still sum to one. Zeroing weights **after** the softmax would not.

## Traps

* The mask's shape must broadcast to (batch, heads, query, key).
* Rows belonging to padding positions still compute something; exclude them from the loss.
* A wrong causal mask does not crash. It lets the model cheat, and the training loss looks wonderful.

## Practise

<details><summary>How would you test that a decoder is causal?</summary>
Change a later token and check that outputs at earlier positions do not change.
</details>

## Key terms

* **Causal mask:** hides later positions.
