Training runs out of memory, and the culprit is usually not the weights. It is the notes the network takes on the way forward, so that it can find its way back. **Activation checkpointing** throws most of those notes away, and works them out again when they are needed.

**You need:** [[Backpropagation in General]] and [[Measuring Memory and Latency]].

## Why the notes exist

The backward pass needs the output of every layer. So the forward pass stores them all: one set per layer, for every example in the batch, and for every token of every sentence. With a long text and a large batch this grows far beyond the weights themselves.

When the model is merely **used**, none of it is needed, and each layer's output can be forgotten as soon as the next layer has read it. That is why a model that runs happily on your machine may refuse to train there.

## Keep every tenth page

Say there are 100 layers. Instead of 100 outputs, store only every tenth one: the **checkpoints**. Going backwards, you arrive at layers 91 to 100 and need their outputs. Start from the stored output of layer 90, run those ten layers forward again, use the results, and throw them away. Then do the same for 81 to 90.

At any moment you hold the 10 checkpoints and the 10 outputs of the stretch you are working on: 20 in place of 100. The price is that each layer runs forward **twice**.

## The same gradient, less memory

```python
import numpy as np
rng = np.random.default_rng(0)
L, width = 100, 64
W = [np.eye(width) + rng.normal(0, 0.05, (width, width)) for _ in range(L)]
x0 = rng.normal(size=(32, width))

def layer(x, w):
    return np.tanh(x @ w)

def train_step(every):
    stored, forward_runs, peak = {0: x0}, 0, 0
    x = x0
    for i in range(L):                                       # forward: keep only some outputs
        x = layer(x, W[i]); forward_runs += 1
        if (i + 1) % every == 0 or i + 1 == L:
            stored[i + 1] = x
        peak = max(peak, len(stored))
    d, grads = x.copy(), [None] * L                          # the loss is the sum of squares / 2
    for start in range(((L - 1) // every) * every, -1, -every):
        end = min(start + every, L)
        inputs = [stored[start]]
        for i in range(start, end - 1):                      # work out the stretch again
            inputs.append(layer(inputs[-1], W[i])); forward_runs += 1
        peak = max(peak, len(stored) + len(inputs) - 1)
        for i in reversed(range(start, end)):
            a = inputs[i - start]
            local = d * (1 - np.tanh(a @ W[i]) ** 2)
            grads[i], d = a.T @ local, local @ W[i].T
        stored.pop(end, None)
    return grads, peak, forward_runs

reference, _, _ = train_step(1)
for every in (1, 5, 10, 25, 50):
    g, peak, runs = train_step(every)
    same = all(np.allclose(a, b) for a, b in zip(g, reference))
    print(f"store every {every:2}: at most {peak:3} outputs held, {runs} layer runs forward, same gradient: {same}")
```

```output
store every  1: at most 101 outputs held, 100 layer runs forward, same gradient: True
store every  5: at most  25 outputs held, 180 layer runs forward, same gradient: True
store every 10: at most  20 outputs held, 190 layer runs forward, same gradient: True
store every 25: at most  29 outputs held, 196 layer runs forward, same gradient: True
store every 50: at most  52 outputs held, 198 layer runs forward, same gradient: True
```

The gradient is not an approximation. It is the same one.

## Reading the numbers

With every output stored, 101 are held. Storing one in ten holds about a fifth of that, for 90 extra runs. Storing fewer checkpoints, one in 25 or 50, does **not** save more: now the stretches between them are long, and they have to be held in full.

The best spacing is near the **square root** of the number of layers, here 10. Memory then grows like √L in place of L ([Chen and others, 2016](https://arxiv.org/abs/1604.06174)).

## What it costs in time

A backward pass takes about twice as long as a forward one. So a normal step costs 1 + 2 = 3 units, and with checkpointing 2 + 2 = 4. That is about **a third more time**.

Often you win some of it back. The memory you saved allows a larger batch, which uses the chip better.

## In practice

In PyTorch you wrap a block of the network:

```python no-run
from torch.utils.checkpoint import checkpoint
x = checkpoint(block, x, use_reentrant=False)      # its inner results are not stored
```

In a Transformer, one block is the natural stretch.

* **Random parts must repeat.** With [[Dropout]], the second run has to silence the same units as the first. Frameworks save the state of the random generator for this. Home-made versions forget it, and the gradient is quietly wrong.
* **Be selective.** Some results are cheap to recompute and large to store, others the reverse. Recomputing only the cheap ones keeps most of the saving for a small part of the cost.
* **Try simpler things first.** [[Mixed Precision Training]] halves the same memory and makes training faster too. A smaller batch with accumulated gradients costs nothing but a few lines.

Do not confuse it with saving the model to disk, which is also called checkpointing ([[Checkpointing and Reproducibility]]).

## Practise

<details><summary>Does activation checkpointing help when a model only generates text?</summary>
No. Without a backward pass nothing is stored for it.
</details>

<details><summary>A network has 64 layers. Roughly how many outputs must be held with the best spacing?</summary>
About 8 checkpoints and 8 within a stretch: 16 in place of 64.
</details>

## Key terms

* **Activations:** the outputs of the layers for the current batch.
* **Activation checkpointing:** storing only some activations and recomputing the rest during the backward pass.
