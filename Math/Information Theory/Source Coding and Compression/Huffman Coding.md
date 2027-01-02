[**Huffman's algorithm**](https://doi.org/10.1109/JRPROC.1952.273898) (1952) builds the best prefix code for known symbol probabilities by a simple greedy rule: keep joining the two rarest.

**You need:** [[Source Coding and Compression]].

## The algorithm

1. Make a leaf for each symbol.
2. Join the two nodes of lowest probability into one, whose probability is their sum.
3. Repeat until one node remains. Reading left as 0 and right as 1 gives the codes.

![A tree joining symbols d and c, then b, then a, with 0 and 1 on the branches.](_figures/huffman.svg)

```python
import heapq
from math import log2

def huffman(p):
    heap = [(v, i, {s: ""}) for i, (s, v) in enumerate(p.items())]
    heapq.heapify(heap)
    n = len(heap)
    while len(heap) > 1:
        v1, _, left = heapq.heappop(heap)
        v2, _, right = heapq.heappop(heap)
        merged = {s: "0" + c for s, c in left.items()} | {s: "1" + c for s, c in right.items()}
        heapq.heappush(heap, (v1 + v2, n, merged))
        n += 1
    return heap[0][2]

def report(p):
    code = huffman(p)
    length = sum(p[s] * len(code[s]) for s in p)
    entropy = -sum(v * log2(v) for v in p.values())
    print({s: code[s] for s in p}, "average", round(length, 4), "entropy", round(entropy, 4))

report({"a": 0.5, "b": 0.25, "c": 0.125, "d": 0.125})
report({"e": 0.4, "t": 0.3, "a": 0.2, "q": 0.1})
report({"yes": 0.99, "no": 0.01})
```

```output
{'a': '0', 'b': '10', 'c': '110', 'd': '111'} average 1.75 entropy 1.75
{'e': '0', 't': '10', 'a': '111', 'q': '110'} average 1.9 entropy 1.8464
{'yes': '1', 'no': '0'} average 1.0 entropy 0.0808
```

## Why join the rarest

The two rarest symbols will have the longest codes, differing only in the last bit. Joining them makes one combined symbol, and the same argument applies again to the smaller alphabet.

## The gap

The average always lies between H and H + 1. It meets H when every probability is a power of 1/2. The last example shows the weakness: a symbol cannot take less than one whole bit, though its entropy is far lower. Coding blocks of symbols, or **arithmetic coding**, closes the gap.

## In AI

Huffman codes live inside JPEG, PNG and gzip. A language model's **tokenizer** also gives frequent strings short representations, though by a different rule.

## Practise

<details><summary>Which two symbols always have codes of equal length?</summary>
The two rarest: they are joined first, as siblings.
</details>

## Key terms

* **Huffman code:** an optimal prefix code built by merging the rarest symbols.
