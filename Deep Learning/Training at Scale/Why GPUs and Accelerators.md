Neural networks spend their time multiplying large matrices: millions of independent multiply-adds. **GPUs** and similar chips do thousands at once and are fed by very fast memory.

**You need:** [[The Multilayer Feedforward Network]] and [[Matrix Multiplication]].

## Many simple workers

A CPU has a few powerful cores that are good at following complicated instructions. A GPU has thousands of simple ones that do the same operation on different numbers. A matrix product is exactly that kind of work.

## The same work, grouped differently

Even on a CPU, handing the hardware a whole matrix beats one number at a time:

```python no-run
import time
import numpy as np
A, B = np.random.rand(200, 200), np.random.rand(200, 200)

t = time.perf_counter()
C = [[sum(A[i, k] * B[k, j] for k in range(200)) for j in range(200)] for i in range(200)]
loop = time.perf_counter() - t

t = time.perf_counter()
D = A @ B
fast = time.perf_counter() - t
print(f"Python loop {loop:.2f} s, matrix multiply {fast * 1000:.2f} ms")
print("same result:", np.allclose(C, D))
```

```text
Python loop 1.12 s, matrix multiply 0.48 ms
same result: True
```

## Two speeds matter

A chip can compute only as fast as data arrives. For each operation ask how many calculations it does per byte loaded (**arithmetic intensity**):

```python
flops_per_s, bytes_per_s = 100e12, 1000e9          # round, assumed accelerator figures
for name, flops, bytes_moved in (
        ("add two vectors", 1, 12),
        ("matrix × vector", 2, 4),
        ("matrix × matrix, 4096 wide", 2 * 4096 ** 3, 3 * 4 * 4096 ** 2)):
    intensity = flops / bytes_moved
    reachable = min(flops_per_s, intensity * bytes_per_s)
    print(f"{name:27} {intensity:7.2f} ops per byte → {reachable / flops_per_s:6.1%} of peak")
```

```output
add two vectors                0.08 ops per byte →   0.1% of peak
matrix × vector                0.50 ops per byte →   0.5% of peak
matrix × matrix, 4096 wide   682.67 ops per byte → 100.0% of peak
```

Large matrix multiplications can use the chip fully; small operations are starved by memory. This is why batching helps so much.

## Reading the intensities

Adding two vectors does one operation for every 12 bytes moved, so the chip waits for memory and reaches 0.1% of its peak. A large matrix product reuses every loaded number thousands of times and can keep the units busy. The aim when writing fast code is to do much arithmetic per byte fetched.

## Kinds of accelerator

| Chip | Note |
| --- | --- |
| **GPU** | general parallel processor, the usual choice |
| **TPU** and other matrix chips | specialised for large matrix operations |
| **NPU** | small, power-efficient, in phones and laptops |

Capacity matters as much as speed: the model, activations and optimiser state must fit in the chip's memory.

## Practise

<details><summary>Why can a GPU be idle even though the model is large?</summary>
It is waiting for data: from memory, from another device or from a slow input pipeline.
</details>

## Key terms

* **Arithmetic intensity:** operations per byte moved.
