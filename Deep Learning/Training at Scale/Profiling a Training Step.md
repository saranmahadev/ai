Before making training faster, find out **where the time goes**. It is often not where you expect.

**You need:** [[Why GPUs and Accelerators]] and [[Mixed Precision Training]].

## Why measure before changing

Guesses about speed are often wrong. Here 90% of the time is spent waiting for data, so making the model twice as fast would cut the step by only 5%.

## Split the step

Time waiting for data separately from computing. Here the loader is deliberately slow:

```python no-run
import time
import torch
from torch import nn

torch.manual_seed(0)
model = nn.Sequential(nn.Linear(512, 1024), nn.ReLU(), nn.Linear(1024, 10))
opt = torch.optim.AdamW(model.parameters())

def load():
    time.sleep(0.03)                                  # stands in for slow reading and preprocessing
    return torch.randn(128, 512), torch.randint(0, 10, (128,))

waiting = computing = 0.0
for _ in range(30):
    t0 = time.perf_counter()
    x, y = load()
    t1 = time.perf_counter()
    loss = nn.functional.cross_entropy(model(x), y)
    opt.zero_grad()
    loss.backward()
    opt.step()
    t2 = time.perf_counter()
    waiting += t1 - t0
    computing += t2 - t1
print(f"waiting for data {waiting / (waiting + computing):.0%}, computing {computing / (waiting + computing):.0%}")

with torch.profiler.profile() as prof:
    model(torch.randn(128, 512)).sum().backward()
top = sorted(prof.key_averages(), key=lambda e: -e.self_cpu_time_total)[:3]
print("most expensive operations:", ", ".join(e.key for e in top))
```

```text
waiting for data 90%, computing 10%
most expensive operations: aten::mm, aten::addmm, aten::normal_
```

The exact figures depend on the machine; the lesson is that a faster model would hardly help here.

## Common findings and fixes

| Finding | Fix |
| --- | --- |
| waiting for data | more loader workers, preprocess once, faster storage |
| low accelerator use | larger batches, avoid moving tensors back and forth every step |
| many small operations | vectorise; compile the model (`torch.compile`) |
| out of memory | smaller batch, mixed precision, activation checkpointing |
| one device slower than the rest | balance the work: all wait for the slowest |

On a GPU, operations run asynchronously: call `torch.cuda.synchronize()` before reading a clock, and skip the first steps, which include warm-up.

## Practise

<details><summary>Why skip the first few steps when timing?</summary>
One-off setup costs make them unrepresentative.
</details>

## Key terms

* **Profiler:** a tool that records where time and memory are spent.
