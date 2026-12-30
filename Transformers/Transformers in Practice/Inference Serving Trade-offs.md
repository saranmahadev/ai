A serving system balances how fast **one user** gets an answer against how much **everyone** gets done per GPU.

**You need:** [[KV-Caching for Autoregressive Inference]] and [[Multi-Query and Grouped-Query Attention]].

## Measures

* **Time to first token:** queueing plus reading the prompt.
* **Time per output token:** how fast text then appears.
* **Throughput:** tokens per second over all users.

## The two wishes

A single user wants their words quickly. The operator wants each GPU serving as many people as possible. Batching helps the second at the expense of the first.

## The batching curve

A decode step costs a fixed amount (reading the weights) plus a little per request. The numbers are illustrative:

```python
fixed, per_request = 20.0, 0.5            # milliseconds
for batch in (1, 8, 32, 128, 512):
    step = fixed + per_request * batch
    print(f"batch {batch:3}: {step:5.0f} ms per token per user, {batch * 1000 / step:6,.0f} tokens per second in all")
```

```output
batch   1:    20 ms per token per user,     49 tokens per second in all
batch   8:    24 ms per token per user,    333 tokens per second in all
batch  32:    36 ms per token per user,    889 tokens per second in all
batch 128:    84 ms per token per user,  1,524 tokens per second in all
batch 512:   276 ms per token per user,  1,855 tokens per second in all
```

Throughput rises steeply, then levels off, while each user's text slows.

```bench
id: batching-tradeoff
title: Latency against throughput
fallback: Change the batch size and compare one user's speed with total throughput.
```

## Reading the curve

From 1 to 32 users, per-user time rises from 20 to 36 ms while total output rises 18-fold: nearly free capacity. From 128 to 512, total output grows only from 1,524 to 1,855 and each user waits over three times longer. The right batch size is the largest that still meets the response time you have promised, and memory may impose a smaller one.

## Memory sets the limit

```python
card, weights, per_token, context = 80e9, 14e9, 512 * 1024, 4096
print("concurrent full-length conversations:", int((card - weights) // (per_token * context)))
```

```output
concurrent full-length conversations: 30
```

Fewer key–value heads, quantization and paged allocation all raise this number ([[Batching and Serving Engines]]).

## Practise

<details><summary>Which matters more for a chat user and for an overnight job?</summary>
Time to first token and steady speed for the user; throughput for the job.
</details>

## Key terms

* **Latency:** how long one request waits.
