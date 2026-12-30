Self-attention treats its input as a **set**: reorder the tokens and the outputs are merely reordered. Position has to be added explicitly.

**You need:** [[Multi-Head Attention]] and [[Attention as Dot Products]].

## See the blindness

```python
import numpy as np
rng = np.random.default_rng(0)
X = rng.normal(size=(5, 8))

def attend(X):
    s = X @ X.T / np.sqrt(X.shape[1])
    A = np.exp(s); A /= A.sum(1, keepdims=True)
    return A @ X

order = [3, 0, 4, 1, 2]
print("reordering inputs only reorders outputs:", np.allclose(attend(X[order]), attend(X)[order]))
```

```output
reordering inputs only reorders outputs: True
```

"Dog bites man" and "man bites dog" would be indistinguishable.

## Why waves

A single position number would grow without bound and swamp the word's vector. Waves stay between −1 and 1. Fast ones distinguish neighbours, slow ones distant places, and together they give each position its own pattern, much as the digits of a clock do.

## Sinusoids

Add to each token a vector of waves of many wavelengths:

$$PE_{(p,2i)} = \sin\frac{p}{10000^{2i/d}},\qquad PE_{(p,2i+1)} = \cos\frac{p}{10000^{2i/d}}$$

```python
def pe(length, d):
    p = np.arange(length)[:, None]
    angles = p / 10000 ** (np.arange(0, d, 2) / d)
    out = np.zeros((length, d))
    out[:, 0::2], out[:, 1::2] = np.sin(angles), np.cos(angles)
    return out

P = pe(100, 64)
print("similarity to position 50:", [round(float(P[50] @ P[p]), 1) for p in (50, 51, 55, 70)])
print("same offset, elsewhere:   ", [round(float(P[10] @ P[p]), 1) for p in (10, 11, 15, 30)])
print("with positions, reordering matters:", not np.allclose(attend(X[order] + pe(5, 8)), attend(X + pe(5, 8))[order]))
```

```output
similarity to position 50: [32.0, 30.9, 23.5, 18.9]
same offset, elsewhere:    [32.0, 30.9, 23.5, 18.9]
with positions, reordering matters: True
```

The similarity of two positions depends only on their **distance**, and falls as they move apart.

```bench
id: position-wave
title: Waves that mark position
fallback: Move along the positions and dimensions and watch the sinusoidal code change.
```

## Reading the similarities

Comparing position 50 with itself and three positions further away gives 32.0, 30.9, 23.5, 18.9, and the same list elsewhere in the sequence. So the model can tell **how far apart** two words are in the same way anywhere, which is what grammar mostly depends on.

## Alternatives

* **Learned** position vectors: simple, but nothing beyond the trained length.
* **Relative** methods such as rotary embeddings act inside attention and are common in current large models ([Su and others, 2021](https://arxiv.org/abs/2104.09864)). See [[Transformers]].

## Practise

<details><summary>Why many wavelengths?</summary>
Short ones distinguish neighbours, long ones distinguish distant parts, and together they give each position a distinct code.
</details>

## Key terms

* **Permutation equivariance:** reordering inputs reorders outputs and changes nothing else.
