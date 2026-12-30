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

## Follow one position through

Here is the last position's vector at every stage, showing the first four of its sixteen numbers.

```python
def show(name, m):
    print(f"{name:22}", np.round(m[-1, :4], 2).tolist())      # the last position, first 4 of 16 numbers

show("input", x)
n1 = layer_norm(x);              show("after first norm", n1)
a = attention(n1);               show("attention output", a)
h = x + a;                       show("added to the input", h)
n2 = layer_norm(h);              show("after second norm", n2)
f = feed_forward(n2);            show("feed-forward output", f)
out = h + f;                     show("added again", out)
print("same as block(x):", np.allclose(out, block(x)))
```

```output
input                  [0.05, -0.17, 0.93, -0.77]
after first norm       [-0.11, -0.4, 1.01, -1.16]
attention output       [-0.61, -0.03, 0.67, -0.47]
added to the input     [-0.56, -0.2, 1.59, -1.24]
after second norm      [-0.48, -0.11, 1.73, -1.18]
feed-forward output    [-0.05, -0.17, -1.32, 0.24]
added again            [-0.61, -0.37, 0.28, -1.0]
same as block(x): True
```

Notice what the two additions do. The input is still present in the final vector: the block has written two corrections onto it, not replaced it. Each norm feeds only a side branch, so the running vector is never rescaled inside the block. The weights here are random, so the particular numbers mean nothing; the order of operations is the point.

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

## A leak that looks fine

Layer normalisation must average over the **features** of one position. Averaging over positions is a one-character mistake, and every shape still matches.

```python
def wrong_norm(x, eps=1e-5):                       # averages over positions instead of features
    return (x - x.mean(0)) / np.sqrt(x.var(0) + eps)

def bad_block(x):
    x = x + attention(wrong_norm(x))
    return x + feed_forward(wrong_norm(x))

moved = np.abs(bad_block(changed) - bad_block(x)).max(1)
print("output shape:", bad_block(x).shape)
print("positions whose output changed:", np.flatnonzero(moved > 1e-12).tolist())
```

```output
output shape: (5, 16)
positions whose output changed: [0, 1, 2, 3, 4]
```

Changing the fourth position now changes the first three. Each position has been normalised using statistics that include later positions, so the model can see its own future. In training this gives an impressively low loss, and then generation fails, because at generation time the future does not exist. The causality test catches it in one line.

## Stacking

A model is embeddings, then N blocks, a final normalisation and the output layer. To see it trained, continue to [[Training a Transformer]] and [[Building and Training a Small GPT]].

## Practise

<details><summary>Which part would let information flow backwards if broken?</summary>
The attention mask.
</details>

## Key terms

* **Block (layer):** one attention sublayer plus one feed-forward sublayer.
