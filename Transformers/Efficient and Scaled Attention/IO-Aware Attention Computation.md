On a GPU, moving numbers in and out of memory can cost more than computing with them. **FlashAttention** computes exact attention in small blocks and never writes the full table.

**You need:** [[Linear Attention Approximations]] and [[Sparse and Local (Windowed) Attention]].

## Why memory is the problem

A processor can multiply far faster than it can fetch from its main memory. Building an n × n table, writing it out and reading it back twice spends most of the time moving data.

## The online softmax

A softmax can be built block by block, keeping only the largest score so far, a running sum and a running output:

```python
import numpy as np
rng = np.random.default_rng(0)
scores, V = rng.normal(0, 5, 1000), rng.normal(size=(1000, 8))

e = np.exp(scores - scores.max())
exact = e @ V / e.sum()

best, total, out = -np.inf, 0.0, np.zeros(8)
for start in range(0, 1000, 64):                        # one block at a time
    s = scores[start:start + 64]
    new = max(best, s.max())
    rescale = np.exp(best - new)                        # shrink what was accumulated
    w = np.exp(s - new)
    total = total * rescale + w.sum()
    out = out * rescale + w @ V[start:start + 64]
    best = new

print("exact, block by block:", np.allclose(out / total, exact))
```

```output
exact, block by block: True
```

```bench
id: online-softmax
title: Block by block
fallback: Step through blocks and watch the running maximum and sum converge to the exact softmax.
```

## How the running sum works

As each block of scores arrives, keep the largest score so far. If a new block raises it, the previous sum is rescaled by the difference before the new terms are added. At the end the result equals the ordinary softmax, although no row was ever held in full.

## Why it is faster

The blocks fit in the fast memory on the chip, and the n × n table is never stored. It does the same arithmetic as ordinary attention, gives the same answer up to rounding, and uses memory proportional to n ([Dao and others, 2022](https://arxiv.org/abs/2205.14135)). In PyTorch, `torch.nn.functional.scaled_dot_product_attention` selects such a kernel when it can.

## Practise

<details><summary>Is this an approximation?</summary>
No. Only the order of computation changes.
</details>

## Key terms

* **IO-aware:** designed around the cost of moving data between memories.
