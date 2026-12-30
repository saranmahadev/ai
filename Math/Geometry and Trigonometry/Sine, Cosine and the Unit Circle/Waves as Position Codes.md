A model that sees words all at once needs to be told their order. One answer is to give every position a list of sine and cosine values at different speeds, like the hands of a clock with many hands. This is the **sinusoidal positional encoding** of the original Transformer.

**You need:** [[Waves and Periodicity]] and [[Logarithms]].

## One hand is not enough

A single fast wave repeats, so positions far apart get the same value. A single slow wave hardly changes between neighbours. Use both, and many in between.

## The recipe

Vaswani and colleagues (2017) gave position p a vector of d numbers, in pairs:

sin(p / 10000^(2i/d)) and cos(p / 10000^(2i/d)), for i = 0, 1, …, d/2 − 1

The first pair turns quickly; the last barely moves over a whole sentence.

```python
from math import sin, cos

def encode(position, d=8):
    code = []
    for i in range(d // 2):
        angle = position / 10000 ** (2 * i / d)
        code += [sin(angle), cos(angle)]
    return code

for p in (0, 1, 2, 100):
    print(f"{p:3}", " ".join(f"{v:5.2f}" for v in encode(p)))
```

```output
  0  0.00  1.00  0.00  1.00  0.00  1.00  0.00  1.00
  1  0.84  0.54  0.10  1.00  0.01  1.00  0.00  1.00
  2  0.91 -0.42  0.20  0.98  0.02  1.00  0.00  1.00
100 -0.51  0.86 -0.54 -0.84  0.84  0.54  0.10  1.00
```

## The hands of a clock

The second hand alone cannot tell 1:00 from 2:00, and the hour hand alone barely moves in a minute. Together they name each moment. The columns of the code do the same for positions.

## Why pairs

Moving k steps turns each pair by a fixed angle, whatever the starting position: it is a rotation. So the dot product of two codes depends only on **how far apart** they are.

```python
def dot(a, b): return sum(x * y for x, y in zip(a, b))

for start in (0, 50, 500):
    print(f"start {start:3}:", [round(dot(encode(start), encode(start + k)), 3) for k in (1, 5, 20)])
```

```output
start   0: [3.535, 3.16, 1.972]
start  50: [3.535, 3.16, 1.972]
start 500: [3.535, 3.16, 1.972]
```

Each row is the same. The reason is the identity sin a sin b + cos a cos b = cos(a − b): each pair contributes the cosine of its own angle difference.

This is one design among several. Many newer models use learned or rotary positions instead, and rotary positions build directly on the same rotation idea. The [[Deep Learning]] and [[Transformers]] courses pick this up.

## Sources

* Ashish Vaswani and others, [Attention Is All You Need](https://arxiv.org/abs/1706.03762), 2017.

## Key terms

* **Positional encoding:** numbers added so a model can tell positions apart.
* **Sinusoidal:** built from sines and cosines.
