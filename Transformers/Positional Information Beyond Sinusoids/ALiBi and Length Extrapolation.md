**ALiBi** adds no position vectors at all. It subtracts from each attention score a penalty that grows with distance.

**You need:** [[Relative Position and RoPE]] and [[Multi-Head Attention]].

## The idea

Instead of telling the model where each token is, tell attention to prefer nearby ones, by different amounts in different heads. A penalty of 0.5 per token means a key 10 back starts 5 points behind, a large handicap before the softmax.

## The bias

For head h, query position i and key position j ≤ i:

$$\text{score}_{ij} = q_i^\top k_j / \sqrt d \;-\; m_h\,(i - j)$$

The slopes m_h are fixed, not learned. With 8 heads they are 1/2, 1/4, …, 1/256.

```python
import numpy as np
slopes = 2.0 ** -np.arange(1, 9)
for head in (0, 3, 7):
    m = slopes[head]
    weights = np.exp(-m * np.arange(3000))
    reach = np.searchsorted(np.cumsum(weights) / weights.sum(), 0.9) + 1
    print(f"head {head + 1}: slope {m:.4f}, 90% of its attention within {reach:4} tokens (equal content scores)")
```

```output
head 1: slope 0.5000, 90% of its attention within    5 tokens (equal content scores)
head 4: slope 0.0625, 90% of its attention within   37 tokens (equal content scores)
head 8: slope 0.0039, 90% of its attention within  590 tokens (equal content scores)
```

Some heads look only nearby; others reach far.

```bench
id: alibi-slopes
title: Distance penalties
fallback: Compare how quickly each head's attention fades with distance.
```

## Reading the three heads

With equal content scores, head 1 places 90% of its attention within 5 tokens, head 4 within 37 and head 8 within 590. The model therefore has short- and long-sighted heads at once. A very strong content match can still overcome the penalty; a weak one from far away cannot.

## Extrapolation

The rule is the same at any distance, so a model can be run on sequences longer than it was trained on with little loss ([Press and others, 2021](https://arxiv.org/abs/2108.12409)). The price is a built-in preference for the recent: distant information must win with a much higher content score.

## Practise

<details><summary>Which head would help with matching a bracket opened long ago?</summary>
One with a small slope, whose penalty grows slowly.
</details>

## Key terms

* **Extrapolation:** working beyond the range seen in training.
