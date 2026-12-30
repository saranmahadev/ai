Each step estimates the gradient from a **batch**. Batch size sets how noisy that estimate is, how well the hardware is used and how much memory is needed.

**You need:** [[Stochastic Gradient Descent]] and [[Learning Rate Schedules and Warmup]].

## What a batch is for

The true gradient is the average over all the data. A batch estimates it from a sample. A bigger sample is more accurate and costs more per step, so you get fewer steps for the same compute.

## Noise falls slowly

The standard deviation of an average of B samples is σ/√B.

```python
import numpy as np
rng = np.random.default_rng(0)
per_example = rng.normal(2.0, 5.0, 1_000_000)          # each example's gradient for one weight
for B in (1, 16, 64, 256):
    means = per_example[: B * 3000].reshape(3000, B).mean(axis=1)
    print(f"batch {B:3}  spread {means.std():.3f}   theory {5 / np.sqrt(B):.3f}")
```

```output
batch   1  spread 4.971   theory 5.000
batch  16  spread 1.249   theory 1.250
batch  64  spread 0.630   theory 0.625
batch 256  spread 0.313   theory 0.312
```

Sixteen times the data buys only a quarter of the noise.

```bench
id: batch-noise
title: Batch size and the noisiness of a training run
fallback: Change the batch size and watch how much the path towards the minimum wobbles.
```

## Reading the spreads

The measured values track σ/√B closely: 4.971, 1.249, 0.630, 0.313. From 64 to 256 costs four times the work and only halves the noise. Early in training, when the direction is obvious, noisy cheap steps make faster progress.

## In practice

* Use a batch that fills the device: parallel hardware makes 64 nearly as quick as 1.
* **Linear scaling rule:** when multiplying the batch by k, try multiplying the learning rate by k, with warmup. It breaks down for very large batches.
* Very large batches have been observed to generalise worse unless the schedule is adjusted ([Keskar and others, 2016](https://arxiv.org/abs/1609.04836)).
* **Gradient accumulation:** add gradients over several small batches before stepping, to imitate a large one.

```python
w, X, y = np.zeros(3), rng.normal(size=(64, 3)), rng.normal(size=64)
grad = lambda A, b: 2 * A.T @ (A @ w - b) / len(b)
pieces = sum(grad(X[i:i + 16], y[i:i + 16]) for i in range(0, 64, 16)) / 4
print(np.allclose(pieces, grad(X, y)))
```

```output
True
```

Layers that compute statistics over the batch, such as batch normalisation, still see only the small batch.

## Practise

<details><summary>How much larger a batch halves the noise?</summary>
Four times.
</details>

## Key terms

* **Gradient accumulation:** summing gradients before updating.
