What usually matters is **how far apart** two words are. **Rotary position embedding (RoPE)** rotates each query and key by an angle proportional to its position, so their dot product depends only on the difference.

**You need:** [[Learned Positional Embeddings]] and [[Multi-Head Attention]].

![Two vectors are each turned by an angle proportional to position; only the difference of the angles affects their dot product.](_figures/rope.svg)

## The clock picture

Give each token's query and key a hand on a clock face, turned further the later the token appears. How well two line up depends on the angle **between** them, which depends only on how many positions apart they are.

## Two numbers, turned by hand

With one pair of numbers and 30° of turn per position, the whole idea can be checked by eye. Query and key start identical.

```python
import numpy as np

def turn(v, angle):
    c, s = np.cos(angle), np.sin(angle)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])

query, key, theta = np.array([1.0, 0.0]), np.array([1.0, 0.0]), np.pi / 6      # 30 degrees a position
for m, n in ((3, 1), (7, 5), (3, 3), (9, 3)):
    a, b = turn(query, m * theta), turn(key, n * theta)
    print(f"query at {m}: {np.round(a, 2)}   key at {n}: {np.round(b, 2)}   score {a @ b:+.2f}")
```

```output
query at 3: [0. 1.]   key at 1: [0.87 0.5 ]   score +0.50
query at 7: [-0.87 -0.5 ]   key at 5: [-0.87  0.5 ]   score +0.50
query at 3: [0. 1.]   key at 3: [0. 1.]   score +1.00
query at 9: [-0. -1.]   key at 3: [0. 1.]   score -1.00
```

Positions 3 and 1 score the same as 7 and 5, both two apart: the angle between the hands is 60°, and cos 60° = 0.5. At the same position the score is the full 1. Six apart the hands point in opposite directions and the score is −1. With one speed, twelve apart would look exactly like zero apart, which is the reason for using many speeds.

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

## Both sides must turn

```python
for m, n in ((2, 5), (10, 13)):
    print(f"positions {m:2} and {n:2}: keys rotated too {rotate(q, m) @ rotate(k, n):+.3f}   queries only {rotate(q, m) @ k:+.3f}")
```

```output
positions  2 and  5: keys rotated too -1.628   queries only -1.763
positions 10 and 13: keys rotated too -1.628   queries only -1.125
```

Rotating both gives the same score for the same distance. Forget the keys and the score depends on where the query sits, which is absolute position again. Nothing crashes, so test this property directly. The same applies when generating with a cache: the cached keys must have been rotated by their own positions, and the new token by its position, not by zero.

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
