Let units **compete** for each input and move only the winner. The units spread out to represent the data: a **codebook**.

**You need:** [[Self-Organizing Maps]].

## Postboxes

Imagine placing four postboxes in a town. Each time someone posts a letter, the nearest box shifts a little towards them. In time the boxes sit where people are.

## Winner takes all

$$w_{\text{win}} \leftarrow w_{\text{win}} + \eta\,(x - w_{\text{win}})$$

This is online [[k-Means Clustering|k-means]].

```bench
id: vq-codebook
title: Build a codebook
fallback: Change the number of code vectors and watch them settle on the data.
```

## Dead units, and a fix

A unit that starts in a lucky place can win far more than its share, while others barely move from a poor spot or never win at all (**dead units**). A **conscience** makes frequent winners handicap themselves:

```python
import numpy as np
rng = np.random.default_rng(0)
centres = np.array([[0, 0], [5, 0], [0, 5], [5, 5]])
X = np.concatenate([rng.normal(c, 0.4, (250, 2)) for c in centres])

def compete(conscience):
    W = rng.normal([0, 0], 0.1, (4, 2))                     # all start near one corner
    wins = np.ones(4)                                       # counts, used by the conscience
    for x in X[rng.permutation(len(X))]:
        d = ((W - x) ** 2).sum(1)
        i = np.argmin(d * (wins / wins.mean() if conscience else 1))
        wins[i] += 1
        W[i] += 0.05 * (x - W[i])
    error = np.mean(((X[:, None] - W[None]) ** 2).sum(2).min(1))
    return np.round((wins - 1) / len(X), 2), error

for name, c in (("plain", False), ("with conscience", True)):
    share, error = compete(c)
    print(f"{name:16} share of wins per unit {share}   average squared error {error:.2f}")
```

```output
plain            share of wins per unit [0.54 0.12 0.12 0.23]   average squared error 3.45
with conscience  share of wins per unit [0.25 0.25 0.25 0.25]   average squared error 0.32
```

## Reading the two rows

Without help one unit wins 54% of the time and the average error is 3.45. With the handicap each wins a quarter and the error falls to 0.32, about a tenth. The codebook is only as good as its coverage of the data.

## Compression

Send the **index** of the nearest code vector instead of the vector:

```python
bits_raw, codes = 2 * 32, 4
print(f"{bits_raw} bits per point → {int(np.log2(codes))} bits, plus the codebook once")
```

```output
64 bits per point → 2 bits, plus the codebook once
```

Vector quantization is used in speech coding, in image and audio tokenizers ([VQ-VAE, 2017](https://arxiv.org/abs/1711.00937)) and in compressing search indexes. Kohonen's **learning vector quantization** is the supervised version.

## Practise

<details><summary>How many bits index a codebook of 1,024 entries?</summary>
10.
</details>

## Key terms

* **Codebook:** the set of representative vectors.
