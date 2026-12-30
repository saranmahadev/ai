A large model does not fit on one GPU. The work can be cut **by matrix**, **by layer** or **by data**.

**You need:** [[Counting a Transformer's Parameters and FLOPs]] and [[Distributed and Data-Parallel Training]].

| Method | What each device holds | Communication |
| --- | --- | --- |
| data parallel | the whole model, part of the batch | gradients, once a step |
| pipeline | some of the layers | activations between stages |
| tensor | a slice of each matrix | every layer |

## Tensor parallelism is exact

Split the first matrix of the feed-forward layer by columns and the second by rows:

```python
import numpy as np
rng = np.random.default_rng(0)
W1, W2 = rng.normal(size=(64, 256)), rng.normal(size=(256, 64))
x = rng.normal(size=(5, 64))
whole = np.maximum(x @ W1, 0) @ W2

parts = [np.maximum(x @ a, 0) @ b for a, b in zip(np.split(W1, 4, axis=1), np.split(W2, 4, axis=0))]
print("same result:", np.allclose(sum(parts), whole))
print(f"weights per device: {(W1.size + W2.size) // 4:,} of {W1.size + W2.size:,}")
```

```output
same result: True
weights per device: 8,192 of 32,768
```

The only communication is one sum at the end, since the ReLU acts on each hidden unit separately ([Megatron-LM](https://arxiv.org/abs/1909.08053)). Attention splits by heads in the same way.

## Pipelines

Devices take turns unless work keeps flowing, so the batch is cut into **micro-batches** ([GPipe](https://arxiv.org/abs/1811.06965)). The slowest stage sets the pace.

Large training runs combine all three, and also split optimiser state across devices ([ZeRO](https://arxiv.org/abs/1910.02054)).

## Practise

<details><summary>Which needs the fastest links between devices?</summary>
Tensor parallelism, which communicates within every layer.
</details>

## Key terms

* **Tensor parallelism:** splitting individual matrix operations across devices.
