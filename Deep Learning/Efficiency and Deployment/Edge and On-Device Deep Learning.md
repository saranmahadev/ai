Running a model on a phone, camera or microcontroller avoids the network: lower delay, work offline, data stays on the device. The budget is small.

**You need:** [[Quantization]], [[Model Pruning]] and [[Knowledge Distillation]].

## The constraints

* **Memory:** from hundreds of kilobytes on a microcontroller to a few gigabytes on a phone.
* **Power and heat:** sustained speed is lower than the first burst.
* **Hardware:** accelerators support particular operations and number formats; unsupported ones fall back to the slow processor.

## Stack the savings, and count honestly

```python
params = 4_000_000
print(f"float32:                 {params * 4 / 1e6:5.1f} MB")
print(f"int8:                    {params * 1 / 1e6:5.1f} MB")
kept = int(params * 0.3)                                        # prune 70% of weights
print(f"70% pruned, int8 values + 2-byte positions: {kept * (1 + 2) / 1e6:5.1f} MB")
print(f"distilled to 1M, int8:   {1_000_000 / 1e6:5.1f} MB")
```

```output
float32:                  16.0 MB
int8:                      4.0 MB
70% pruned, int8 values + 2-byte positions:   3.6 MB
distilled to 1M, int8:     1.0 MB
```

Unstructured pruning saves less than it appears, because positions must be stored. A smaller **architecture** is often the better first step: [MobileNet](https://arxiv.org/abs/1704.04861) splits convolutions into cheap parts.

```python
full = 3 * 3 * 128 * 128
separable = 3 * 3 * 128 + 128 * 128
print(f"3×3 convolution, 128 → 128: {full:,} weights; depthwise separable: {separable:,}")
```

```output
3×3 convolution, 128 → 128: 147,456 weights; depthwise separable: 17,536
```

## A workflow

1. Set targets: size, latency, accuracy, power.
2. Start with a small architecture; distil from a larger one.
3. Quantize, then prune if still needed.
4. Convert to the device's runtime (for example ONNX Runtime, LiteRT, Core ML, ExecuTorch).
5. **Test on the device**, including that the converted model gives the same answers.

## Practise

<details><summary>Why test accuracy again after conversion?</summary>
Quantization and different operator implementations can change outputs.
</details>

## Key terms

* **Runtime:** the software that executes a model on a device.
