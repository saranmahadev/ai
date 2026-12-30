Entropy is not only a metaphor for uncertainty. It is the **shortest average message**, in bits, that can describe outcomes without loss.

**You need:** [[Entropy]] and [[KL Divergence]].

## Codes

Give each symbol a string of bits. Frequent symbols should get short strings, as in Morse code. For decoding to be unambiguous without separators, no codeword may begin another: a **prefix code**.

```python
code = {"a": "0", "b": "10", "c": "110", "d": "111"}
message = "abacad"
bits = "".join(code[c] for c in message)
back, buffer, lookup = "", "", {v: k for k, v in code.items()}
for bit in bits:
    buffer += bit
    if buffer in lookup:
        back, buffer = back + lookup[buffer], ""
print(bits, len(bits), back)
```

```output
01001100111 11 abacad
```

## A budget of short words

Short codewords are scarce: using 0 for one symbol rules out every word starting with 0. Spend the short ones on frequent symbols, where each saved bit is saved often.

## The limit

Codeword lengths l of a prefix code must satisfy Σ 2^(−l) ≤ 1 (**Kraft's inequality**). Under that constraint, the average length is smallest when l = −log₂ p, which averages to H.

**Shannon's source coding theorem:** no lossless code averages fewer than H bits per symbol, and one can get arbitrarily close by coding long blocks.

## Using the wrong model

Design a code for q while the data follows p, and the average length is the cross-entropy H(p, q). The waste is exactly D(p‖q).

```python
from math import log2
p = {"a": 0.5, "b": 0.25, "c": 0.125, "d": 0.125}
right = {s: -log2(v) for s, v in p.items()}
print("matched code", sum(p[s] * right[s] for s in p), "bits")
print("equal lengths", sum(p[s] * 2 for s in p), "bits")
```

```output
matched code 1.75 bits
equal lengths 2.0 bits
```

## Prediction is compression

A model that predicts the next symbol well can encode the data briefly (**arithmetic coding** turns its probabilities into bits). So lowering a language model's cross-entropy is the same as compressing its text better. Shannon estimated in 1951 that English carries only about 0.6 to 1.3 bits per letter, far below the 4.7 of a uniform alphabet.

```python
import zlib, random
random.seed(0)
repetitive = b"the cat sat on the mat. " * 400
noise = bytes(random.getrandbits(8) for _ in range(len(repetitive)))
print(len(repetitive), len(zlib.compress(repetitive)) < 200, len(zlib.compress(noise)) >= len(noise))
```

```output
9600 True True
```

Patterns compress. Pure noise does not, and no method can shrink every file.

## Sources

* Claude Shannon, "A mathematical theory of communication", *Bell System Technical Journal*, 1948.
* Grégoire Delétang and others, [Language modeling is compression](https://arxiv.org/abs/2309.10668), 2023.

## Practise

<details><summary>Can the codes 0 and 01 be used together?</summary>
Not as a prefix code: 0 begins 01.
</details>

## Key terms

* **Prefix code:** no codeword is the start of another.
* **Source coding theorem:** entropy is the limit of lossless compression.
