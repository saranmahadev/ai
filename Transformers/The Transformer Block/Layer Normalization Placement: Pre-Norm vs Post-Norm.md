Every block normalises its vectors, and **where** it does so matters for training. **Post-norm** normalises after the addition; **pre-norm** normalises only the copy that enters a sublayer.

**You need:** [[Residual Connections in Transformers]].

![Post-norm places normalisation on the main path; pre-norm places it on the side branch.](_figures/norms.svg)

| | Formula | Main path |
| --- | --- | --- |
| post-norm | x ← LN(x + f(x)) | rescaled at every sublayer |
| pre-norm | x ← x + f(LN(x)) | untouched by normalisation |

```bench
id: prenorm-postnorm
title: Two placements
fallback: Stack layers with each placement and compare the size of the running vector.
```

## What normalising does

LayerNorm rescales a vector to a standard spread. It keeps numbers in a range where the next sublayer behaves well, whatever happened below. The only question is whether the main path goes **through** it.

## In the residual stream

```python
import numpy as np
rng = np.random.default_rng(0)
norm = lambda v: (v - v.mean()) / v.std()
post = pre = rng.normal(size=64)
for layer in range(1, 13):
    W = rng.normal(0, 1 / 8, (64, 64))
    post = norm(post + np.tanh(W @ post))
    pre = pre + np.tanh(W @ norm(pre))
    if layer % 4 == 0:
        print(f"layer {layer:2}: post-norm length {np.linalg.norm(post):5.1f}   pre-norm length {np.linalg.norm(pre):5.1f}")
```

```output
layer  4: post-norm length   8.0   pre-norm length  11.8
layer  8: post-norm length   8.0   pre-norm length  14.8
layer 12: post-norm length   8.0   pre-norm length  17.4
```

Post-norm resets the scale each time. In pre-norm the stream grows as corrections pile up, which is why pre-norm models add one last normalisation before the output.

## Why this affects gradients

In pre-norm the path from output to input is plain additions, so the gradient travels unchanged. In post-norm every layer's normalisation sits on that path and rescales it each time, which makes early layers sensitive to the learning rate, hence the warm-up in the original paper.

## The practical difference

The original Transformer used post-norm with a learning-rate warm-up. Pre-norm trains more stably in deep stacks ([Xiong and others, 2020](https://arxiv.org/abs/2002.04745)), and most current language models use it. [[Training a Transformer]] shows post-norm failing at a high learning rate where pre-norm does not.

## Practise

<details><summary>Where does pre-norm need an extra normalisation?</summary>
After the last block, before the output layer.
</details>

## Key terms

* **Pre-norm:** normalising the input of each sublayer.
