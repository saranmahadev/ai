One wide layer can represent almost anything, yet practical networks are deep. For some functions depth is **exponentially** cheaper than width.

**You need:** [[Universal Approximation]] and [[The Multilayer Feedforward Network]].

## The paper-folding picture

Fold a strip of paper, then fold the folded strip. Each fold doubles the layers, so ten folds make 1,024, far more than ten separate cuts would. A layer of a network can fold its input in the same sense, and the next layer acts on the folded result.

## Folding

A "tent" function made from two ReLUs folds the interval in half. Apply it again and the folds double.

```python
import numpy as np
relu = lambda z: np.maximum(z, 0)
tent = lambda x: 2 * relu(x) - 4 * relu(x - 0.5)

x = np.linspace(0, 1, 100_001)
y = x.copy()
for depth in range(1, 9):
    y = tent(y)
    slopes = np.sign(np.diff(y))
    pieces = 1 + int(np.sum(slopes[1:] * slopes[:-1] < 0))
    print(f"depth {depth}: {pieces:3} linear pieces using {2 * depth:2} ReLU units (one layer needs about {pieces - 1})")
```

```output
depth 1:   2 linear pieces using  2 ReLU units (one layer needs about 1)
depth 2:   4 linear pieces using  4 ReLU units (one layer needs about 3)
depth 3:   8 linear pieces using  6 ReLU units (one layer needs about 7)
depth 4:  16 linear pieces using  8 ReLU units (one layer needs about 15)
depth 5:  32 linear pieces using 10 ReLU units (one layer needs about 31)
depth 6:  64 linear pieces using 12 ReLU units (one layer needs about 63)
depth 7: 128 linear pieces using 14 ReLU units (one layer needs about 127)
depth 8: 256 linear pieces using 16 ReLU units (one layer needs about 255)
```

A single hidden layer of n ReLUs on one input makes at most n + 1 pieces. Depth gets 2ᵈ pieces from 2d units (Telgarsky, [2016](https://arxiv.org/abs/1602.04485)).

```bench
id: depth-vs-width
title: Deep or wide?
fallback: Compare the pieces produced by adding layers with adding units.
```

## Reading the table

At depth 8, 16 units give 256 straight pieces; a single hidden layer would need about 255 units. The gap doubles with every further layer. This is an argument for particular functions built by repetition. For other functions depth may give much less.

## Composition

Real data is often built in levels: edges, shapes, objects; letters, words, sentences. A deep network can reuse what one level computes in many places above.

## The price

Deep networks are harder to train: gradients can vanish or explode. The next chapters are largely about solving that.

## Practise

<details><summary>Pieces after 10 tent layers?</summary>
1,024.
</details>

## Key terms

* **Depth efficiency:** functions cheap for deep networks and costly for shallow ones.
