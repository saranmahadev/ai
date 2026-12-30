A server runs many requests together, because a GPU is wasted on one. How the batch is managed decides throughput.

**You need:** [[KV-Caching for Autoregressive Inference]].

## Why requests are batched at all

Reading the model's weights from memory costs the same whether one request or fifty use them. Running many together shares that cost.

## Static and continuous batching

Answers differ in length. A **static** batch waits for its longest member. **Continuous** batching replaces a finished request immediately.

```python
import numpy as np
rng = np.random.default_rng(0)
lengths = rng.geometric(1 / 100, 200)            # tokens to generate for 200 requests
slots = 8

static = sum(lengths[i:i + slots].max() for i in range(0, 200, slots))

queue, running, steps = list(lengths), [], 0
while queue or running:
    while queue and len(running) < slots:
        running.append(queue.pop(0))             # fill free slots at once
    running = [r - 1 for r in running if r > 1]
    steps += 1

print(f"tokens to produce: {lengths.sum():,}")
print(f"static batching:     {static:,} steps, {lengths.sum() / (static * slots):.0%} of slots busy")
print(f"continuous batching: {steps:,} steps, {lengths.sum() / (steps * slots):.0%} of slots busy")
```

```output
tokens to produce: 22,574
static batching:     7,159 steps, 39% of slots busy
continuous batching: 2,887 steps, 98% of slots busy
```

## Reading the two runs

Static batching waits for the longest answer in each batch, so finished slots sit idle: 39% busy and 7,159 steps. Refilling slots as they free gives 98% and 2,887 steps, the same tokens in less than half the steps. The gain comes from scheduling alone; the model is unchanged.

## What serving engines add

* **Paged KV cache:** memory handed out in small blocks, so none is reserved for tokens not yet generated ([vLLM's PagedAttention](https://arxiv.org/abs/2309.06180)).
* **Prefix sharing:** requests with the same opening reuse its cache.
* **Chunked prefill:** long prompts are split so they do not stall everyone's decoding.
* **Quantization and speculative decoding.**

Continuous batching was described for Transformers in Orca (Yu and others, OSDI 2022). See [[Inference Serving Trade-offs]].

## Practise

<details><summary>Why does a larger batch raise latency a little and throughput a lot?</summary>
Each step reads the weights once for all requests; adding a request adds little time but a whole extra token per step.
</details>

## Key terms

* **Throughput:** tokens produced per second across all requests.
