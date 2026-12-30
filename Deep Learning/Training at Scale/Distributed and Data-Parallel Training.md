**Data parallelism** puts a copy of the model on each device, gives each a different slice of the batch, and averages the gradients so that all copies stay identical.

**You need:** [[Why GPUs and Accelerators]] and [[Batch Size and Training Dynamics]].

![Each device computes gradients on its own slice of data; the gradients are averaged and every copy takes the same step.](_figures/data_parallel.svg)

## Why it works

The gradient of an average loss is the average of the gradients. So computing parts on different devices and combining them gives the same step as one large device would take.

## It gives the same answer, if weighted correctly

```python
import numpy as np
rng = np.random.default_rng(0)
X, y, w = rng.normal(size=(10, 3)), rng.normal(size=10), np.zeros(3)

def gradient(rows):
    return X[rows].T @ (X[rows] @ w - y[rows]) / len(rows)

shards = [range(0, 4), range(4, 8), range(8, 10)]          # unequal sizes
plain = np.mean([gradient(list(s)) for s in shards], axis=0)
weighted = sum(len(s) * gradient(list(s)) for s in shards) / 10
print("one device:      ", np.round(gradient(list(range(10))), 4))
print("weighted average:", np.round(weighted, 4))
print("plain average:   ", np.round(plain, 4))
```

```output
one device:       [0.2915 0.1688 0.1183]
weighted average: [0.2915 0.1688 0.1183]
plain average:    [0.2986 0.1915 0.1198]
```

A plain average is right only when the shards are equal in size.

## All-reduce

Sending everything to one device makes it a bottleneck. In a **ring**, each passes one chunk to its neighbour, and after 2(N−1) rounds everyone has the sum:

```python
N = 4
data = [rng.integers(0, 10, N).astype(float) for _ in range(N)]      # one chunk per device position
total = sum(data)
for step in range(N - 1):                                  # reduce: pass and add
    for d in range(N):
        src, chunk = (d - 1) % N, (d - 1 - step) % N
        data[d][chunk] += data[src][chunk]
for step in range(N - 1):                                  # share the finished chunks
    for d in range(N):
        src, chunk = (d - 1) % N, (d - step) % N
        data[d][chunk] = data[src][chunk]
print("true sum:", total)
print("every device has it:", all(np.array_equal(d, total) for d in data))
```

```output
true sum: [22. 15. 17. 20.]
every device has it: True
```

Each device sends a fixed 2(N−1)/N of the data, almost regardless of N.

## Reading the ring

Each device sends only one chunk at a time, and after two trips round the ring all hold the full sum. No device handles more traffic than another, so adding devices does not create a bottleneck, though each extra hop adds a little delay.

## Scaling is not free

* With a fixed total batch, each device's share shrinks while communication stays: speed-up flattens.
* With a fixed batch **per device**, the total batch grows, and the learning rate and warm-up usually need adjusting ([Goyal and others, 2017](https://arxiv.org/abs/1706.02677)).

In PyTorch this is `DistributedDataParallel`.

## Practise

<details><summary>Why must every copy start with the same weights?</summary>
They only ever receive the same update; differences would persist.
</details>

## Key terms

* **All-reduce:** combining values from all devices and giving everyone the result.
