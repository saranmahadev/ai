Let each token look only at a **window** of nearby tokens. Cost then grows in proportion to length instead of its square.

**You need:** [[Attention Masks: Padding and Causal Masking]] and [[Why Attention Replaced Recurrence]].

## The assumption

Most of what a token needs is nearby: the previous words, the current sentence. A window bets on that and drops direct links to distant text.

## Count the pairs

```python
def full(n):
    return n * (n + 1) // 2

def windowed(n, w):
    return sum(min(i + 1, w) for i in range(n))

for n in (1_000, 10_000, 100_000):
    print(f"{n:7,} tokens: full {full(n):14,}   window 512: {windowed(n, 512):11,}")
```

```output
  1,000 tokens: full        500,500   window 512:     381,184
 10,000 tokens: full     50,005,000   window 512:   4,989,184
100,000 tokens: full  5,000,050,000   window 512:  51,069,184
```

## Information still travels

With layers stacked, a token reaches further through its neighbours: each layer extends the reach by w − 1.

```python
import numpy as np
n, w = 30, 4
allowed = np.array([[0 <= i - j < w for j in range(n)] for i in range(n)])
reach = np.eye(n, dtype=bool)
for layer in range(1, 5):
    reach = allowed.astype(int) @ reach.astype(int) > 0
    print(f"after {layer} layers, the last token can draw on the previous {reach[-1].sum()} tokens")
```

```output
after 1 layers, the last token can draw on the previous 4 tokens
after 2 layers, the last token can draw on the previous 7 tokens
after 3 layers, the last token can draw on the previous 10 tokens
after 4 layers, the last token can draw on the previous 13 tokens
```

```bench
id: windowed-attention
title: A moving window
fallback: Change the window size and see which tokens each position can reach.
```

## Reading both tables

At 1,000 tokens a 512 window saves little, since the window covers most of the text. At 100,000 it cuts five billion pairs to 51 million, about a hundredfold. Reach grows with depth, but information relayed through many layers can be diluted, which is why models mix in some full-attention layers or global tokens.

## Variants

Models mix windows with a few **global** tokens, strided patterns, or some full-attention layers ([Child and others, 2019](https://arxiv.org/abs/1904.10509); [Longformer](https://arxiv.org/abs/2004.05150); Mistral 7B uses a sliding window).

## Keep the first token

A window that drops the very first token breaks most trained models, for a reason that has nothing to do with its meaning: see [[Attention Sinks]].

## Practise

<details><summary>What is lost?</summary>
Direct, one-step access to distant tokens; information must be relayed and can be diluted.
</details>

## Key terms

* **Window:** the recent tokens a position may attend to.
