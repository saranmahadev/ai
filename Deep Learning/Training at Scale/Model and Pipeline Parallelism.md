When a model and its optimiser state do not fit on one device, the **model itself** has to be split.

**You need:** [[Distributed and Data-Parallel Training]] and [[Measuring Memory and Latency]].

## Why it is needed

```python
params = 70e9
weights = params * 2                                # 16-bit weights
adam = params * (4 + 4 + 4)                         # float32 master copy and two moments
print(f"weights {weights / 1e9:.0f} GB, optimiser state {adam / 1e9:.0f} GB, total {(weights + adam) / 1e9:.0f} GB")
print(f"spread over 16 devices: {(weights + adam) / 16 / 1e9:.0f} GB each")
```

```output
weights 140 GB, optimiser state 840 GB, total 980 GB
spread over 16 devices: 61 GB each
```

That is before activations.

## Where the 980 GB comes from

The weights are 140 GB. The optimiser state here is six times that, 840 GB, because training keeps extra numbers for every weight. So a model that merely fits for use may be far too large to train on the same devices.

## Ways to split

| Method | Splits | Communicates |
| --- | --- | --- |
| **pipeline** | layers, into stages | activations between stages |
| **tensor** | each large matrix | partial results inside every layer |
| **sharded data parallel** (ZeRO, FSDP) | weights and optimiser state | gathers each layer just before use |

Large runs combine them. Sources: [GPipe](https://arxiv.org/abs/1811.06965), [Megatron-LM](https://arxiv.org/abs/1909.08053), [ZeRO](https://arxiv.org/abs/1910.02054).

## Tensor parallelism in one line

A matrix product can be computed column block by column block:

```python
import numpy as np
rng = np.random.default_rng(0)
x, W = rng.normal(size=(2, 8)), rng.normal(size=(8, 12))
parts = np.split(W, 3, axis=1)                       # one block per device
together = np.concatenate([x @ part for part in parts], axis=1)
print("same as on one device:", np.allclose(together, x @ W))
```

```output
same as on one device: True
```

## The pipeline bubble

With S stages and a batch cut into M **micro-batches**, stages wait while the pipeline fills and drains:

```python
S = 4
for M in (1, 4, 16, 64):
    print(f"{M:2} micro-batches: devices busy {M / (M + S - 1):.0%} of the time")
```

```output
 1 micro-batches: devices busy 25% of the time
 4 micro-batches: devices busy 57% of the time
16 micro-batches: devices busy 84% of the time
64 micro-batches: devices busy 96% of the time
```

## Reading the bubble

With one micro-batch the four stages work one after another and are busy a quarter of the time. With 64 they are busy 96% of the time. More, smaller micro-batches fill the pipeline better, until each is too small to use a device well.

## Saving memory instead

**Activation checkpointing** stores only some activations and recomputes the rest during the backward pass: much less memory for some extra compute ([Chen and others, 2016](https://arxiv.org/abs/1604.06174)).

## Practise

<details><summary>Which method needs the fastest links?</summary>
Tensor parallelism: devices communicate within every layer.
</details>

## Key terms

* **Sharding:** holding only a part on each device.
