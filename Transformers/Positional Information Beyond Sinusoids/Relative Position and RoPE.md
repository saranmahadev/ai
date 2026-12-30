What usually matters is **how far apart** two words are. **Rotary position embedding (RoPE)** rotates each query and key by an angle proportional to its position, so their dot product depends only on the difference.

**You need:** [[Learned Positional Embeddings]] and [[Multi-Head Attention]].

![Two vectors are each turned by an angle proportional to position; only the difference of the angles affects their dot product.](_figures/rope.svg)

## The clock picture

Give each token's query and key a hand on a clock face, turned further the later the token appears. How well two line up depends on the angle **between** them, which depends only on how many positions apart they are.

## The rotation

Take the numbers of a query or key in pairs. For position p, turn each pair by angle pθ:

$$R(p\theta) = \begin{pmatrix} \cos p\theta & -\sin p\theta \\ \sin p\theta & \cos p\theta \end{pmatrix}$$

## Why the result is relative

Rotations preserve lengths and angles, and the transpose of a rotation is the opposite rotation:

$$(R(m\theta)q)^\top (R(n\theta)k) = q^\top R(m\theta)^\top R(n\theta)\, k = q^\top R((n-m)\theta)\, k$$

Only n − m is left.

```python
import numpy as np

def rotate(v, position, base=10000.0):
    d = len(v)
    theta = position * base ** (-np.arange(0, d, 2) / d)       # one speed per pair of dimensions
    out = np.empty(d)
    out[0::2] = v[0::2] * np.cos(theta) - v[1::2] * np.sin(theta)
    out[1::2] = v[0::2] * np.sin(theta) + v[1::2] * np.cos(theta)
    return out

rng = np.random.default_rng(0)
q, k = rng.normal(size=8), rng.normal(size=8)
for m, n in ((2, 5), (10, 13), (1000, 1003), (2, 9)):
    print(f"positions {m:4} and {n:4}: score {rotate(q, m) @ rotate(k, n):.5f}")
```

```output
positions    2 and    5: score -1.62843
positions   10 and   13: score -1.62843
positions 1000 and 1003: score -1.62843
positions    2 and    9: score -1.35945
```

Same distance, same score, even far from where training happened.

```bench
id: rope-relative
title: Rotate two vectors
fallback: Move two positions together and see the score stay the same.
```

## Reading the scores

Positions (2, 5), (10, 13) and (1000, 1003) all differ by 3 and give exactly −1.62843. Positions (2, 9) differ by 7 and give another value. A single speed would repeat after one turn and confuse distant positions with near ones, which is why each pair of dimensions turns at its own rate.

## Many speeds

Early pairs turn quickly and distinguish neighbours; later pairs turn slowly and distinguish far-apart tokens, like the hands of a clock:

```python
d = 8
for i in range(0, d, 2):
    theta = 10000 ** (-i / d)
    print(f"pair {i // 2}: one full turn every {2 * np.pi / theta:8,.0f} positions")
```

```output
pair 0: one full turn every        6 positions
pair 1: one full turn every       63 positions
pair 2: one full turn every      628 positions
pair 3: one full turn every    6,283 positions
```

## In practice

RoPE rotates **queries and keys only**, inside every attention layer, and adds no parameters. LLaMA, PaLM and many others use it. Running far beyond the trained length still degrades; rescaling positions ([position interpolation](https://arxiv.org/abs/2306.15595)) helps after some further training.

Source: Su and others, [RoFormer](https://arxiv.org/abs/2104.09864) (2021).

## Practise

<details><summary>Why are the values not rotated?</summary>
Position needs to affect which tokens attend to which, which is set by queries and keys.
</details>

## Key terms

* **Relative position:** the distance between two tokens.
