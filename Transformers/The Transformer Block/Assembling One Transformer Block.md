A block is two sublayers, each with a normalisation and a residual addition: **attention** to exchange information, then **feed-forward** to process it.

**You need:** [[Multi-Head Attention]], [[Residual Connections in Transformers]], [[Layer Normalization Placement: Pre-Norm vs Post-Norm]] and [[The Feed-Forward Sublayer]].

![A vector passes through normalisation and attention, is added back, then through normalisation and a feed-forward layer, and is added back again.](_figures/block.svg)

## The order of operations

Read the block as two rounds. First, normalise, let positions **exchange** information, add the result back. Second, normalise, let each position **process** what it gathered, add back.

## The whole block in NumPy

```python
import numpy as np
rng = np.random.default_rng(0)

def layer_norm(x, eps=1e-5):
    return (x - x.mean(-1, keepdims=True)) / np.sqrt(x.var(-1, keepdims=True) + eps)

def softmax(z):
    e = np.exp(z - z.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)

d, heads = 16, 4
W = {name: rng.normal(0, d ** -0.5, (d, d)) for name in ("q", "k", "v", "o")}
W1, W2 = rng.normal(0, d ** -0.5, (d, 4 * d)), rng.normal(0, (4 * d) ** -0.5, (4 * d, d))

def attention(x):
    T = len(x)
    split = lambda m: (x @ W[m]).reshape(T, heads, -1).transpose(1, 0, 2)     # (heads, T, d/heads)
    q, k, v = split("q"), split("k"), split("v")
    scores = q @ k.transpose(0, 2, 1) / np.sqrt(d // heads)
    scores = np.where(np.tril(np.ones((T, T))) == 1, scores, -np.inf)
    return (softmax(scores) @ v).transpose(1, 0, 2).reshape(T, d) @ W["o"]

def feed_forward(x):
    return np.maximum(x @ W1, 0) @ W2

def block(x):
    x = x + attention(layer_norm(x))          # mix information between positions
    return x + feed_forward(layer_norm(x))    # process each position

x = rng.normal(size=(5, d))                   # 5 positions
y = block(x)
print("shape in", x.shape, "out", y.shape)
```

```output
shape in (5, 16) out (5, 16)
```

The shape does not change, so blocks can be stacked any number of times.

## Test what you claim

```python
changed = x.copy()
changed[3, 0] += 1.0                           # alter one number at the 4th position
moved = np.abs(block(changed) - y).max(1)
print("positions whose output changed:", np.flatnonzero(moved > 1e-12).tolist())
```

```output
positions whose output changed: [3, 4]
```

Only positions from the changed one onwards differ: the block is causal. (Change one number, not the whole vector by the same amount: LayerNorm removes a constant shift, so attention would never see it.)

## Why the tests are worth writing

A block with a broken mask or a missing residual still returns the right shape and still trains somewhat. The test states a property that must hold, that a change at one position cannot affect earlier ones, and checks it. Write the same kind of test for padding, and for equal results when generating one token at a time.

## Stacking

A model is embeddings, then N blocks, a final normalisation and the output layer. To see it trained, continue to [[Training a Transformer]] and [[Building and Training a Small GPT]].

## Practise

<details><summary>Which part would let information flow backwards if broken?</summary>
The attention mask.
</details>

## Key terms

* **Block (layer):** one attention sublayer plus one feed-forward sublayer.
