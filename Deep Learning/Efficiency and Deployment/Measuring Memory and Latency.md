Before compressing a model, work out what it costs. A few multiplications tell you whether it fits and roughly how fast it can ever be.

**You need:** [[The Multilayer Feedforward Network]] and [[Floating Point]].

## Why estimate first

An estimate takes a minute and rules out plans that could never work, such as a 28 GB model on a 16 GB machine, before any code is written.

## Parameters and operations

A dense layer with n inputs and m outputs has n·m + m parameters and about n·m **multiply-accumulates**. A convolution reuses its weights at every position, so it has few parameters but many operations.

```python
def dense(n, m):
    return n * m + m, n * m

def conv(k, channels_in, channels_out, size):
    return k * k * channels_in * channels_out + channels_out, k * k * channels_in * channels_out * size * size

for name, (params, macs) in (("dense 4096 → 4096", dense(4096, 4096)), ("3×3 conv, 64 → 64, on 224×224", conv(3, 64, 64, 224))):
    print(f"{name:30} {params:>12,} parameters {macs:>14,} multiply-adds")
```

```output
dense 4096 → 4096                16,781,312 parameters     16,777,216 multiply-adds
3×3 conv, 64 → 64, on 224×224        36,928 parameters  1,849,688,064 multiply-adds
```

## Memory

Weights need parameters × bytes each. A language model also keeps a **key–value cache** for every token in the context ([[Self-Attention from Scratch]]):

```python
GB = 1e9
params = 7e9
for name, bytes_each in (("float32", 4), ("float16", 2), ("int8", 1), ("4-bit", 0.5)):
    print(f"{name:8} weights: {params * bytes_each / GB:5.1f} GB")

layers, heads, head_dim, tokens = 32, 32, 128, 8000          # an assumed 7B-class shape
cache = 2 * layers * heads * head_dim * tokens * 2            # keys and values, 2 bytes each
print(f"cache for one {tokens:,}-token conversation: {cache / GB:.1f} GB")
```

```output
float32  weights:  28.0 GB
float16  weights:  14.0 GB
int8     weights:   7.0 GB
4-bit    weights:   3.5 GB
cache for one 8,000-token conversation: 4.2 GB
```

Training needs much more: gradients, optimiser state and stored activations.

## Speed: two limits

* **Compute-bound:** time ≥ operations ÷ operations per second.
* **Memory-bound:** time ≥ bytes moved ÷ bytes per second.

Generating text one token at a time reads every weight once per token, so memory usually limits it:

```python
for device, bandwidth in (("50 GB/s (laptop-like)", 50), ("1,000 GB/s (data-centre GPU-like)", 1000)):
    for name, size in (("float16", 14), ("4-bit", 3.5)):
        print(f"{device:34} {name:8} at most {bandwidth / size:5.0f} tokens/s")
```

```output
50 GB/s (laptop-like)              float16  at most     4 tokens/s
50 GB/s (laptop-like)              4-bit    at most    14 tokens/s
1,000 GB/s (data-centre GPU-like)  float16  at most    71 tokens/s
1,000 GB/s (data-centre GPU-like)  4-bit    at most   286 tokens/s
```

These are ceilings, with round illustrative figures. That is why smaller numbers make generation faster, and why serving many requests in one **batch** raises total throughput.

## Reading the two layers

The dense layer has 16.8 million parameters and as many operations. The convolution has 36,928 parameters and 1.85 **billion** operations, because each weight is used at 50,176 positions. A small file is not necessarily a fast model.

## Then measure

Real speed depends on the software and hardware. Time the actual model on the actual device, after a warm-up, and report a median and a slow-case percentile.

## Practise

<details><summary>Roughly how much memory do 13 billion float16 weights need?</summary>
26 GB.
</details>

## Key terms

* **MAC:** one multiplication and one addition.
* **Latency:** time for one answer. **Throughput:** answers per second.
