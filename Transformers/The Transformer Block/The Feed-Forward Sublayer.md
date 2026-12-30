After attention has mixed information **between** positions, a small two-layer network processes **each position on its own**.

**You need:** [[Residual Connections in Transformers]] and [[The Artificial Neuron and Activation Functions]].

$$\mathrm{FFN}(x) = W_2\, \phi(W_1 x + b_1) + b_2$$

The hidden layer is usually about **four times** the model's width, so most of a block's parameters are here.

```python
import numpy as np
rng = np.random.default_rng(0)
d = 8
W1, W2 = rng.normal(size=(d, 4 * d)), rng.normal(size=(4 * d, d))
ffn = lambda x: np.maximum(x @ W1, 0) @ W2

x = rng.normal(size=(3, d))                       # three positions
together = ffn(x)
one_by_one = np.stack([ffn(row) for row in x])
print("each position independent:", np.allclose(together, one_by_one))

d = 512
attention, feed = 4 * (d * d + d), (d * 4 * d + 4 * d) + (4 * d * d + d)
print(f"width {d}: attention {attention:,} parameters, feed-forward {feed:,}")
```

```output
each position independent: True
width 512: attention 1,050,624 parameters, feed-forward 2,099,712
```

## Why attention is not enough

Attention forms weighted averages of value vectors. Averaging mixes information and does little to **transform** it. The non-linear layer after it does the transforming, the same way at every position.

## What it does

Expand, apply a non-linearity, contract. Studies suggest these layers store much factual association, acting somewhat like a key–value memory ([Geva and others, 2020](https://arxiv.org/abs/2012.14913)).

The original used ReLU; GPT and BERT use GELU; many recent models use gated forms ([[Modern Feed-Forward Variants: SwiGLU and GeGLU]]).

## Reading the counts

At width 512 the feed-forward part has 2.1 million parameters to attention's 1.05 million, twice as many, from the 4× hidden width. The independence check matters in practice: because positions do not interact here, this sublayer can be computed for all of them at once, and during generation only for the newest one.

## Practise

<details><summary>Which sublayer lets one token see another?</summary>
Attention only.
</details>

## Key terms

* **Position-wise:** applied separately to each position, with shared weights.
