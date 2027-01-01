Large weights make a network brittle, so we pull them gently towards zero while training. With Adam, the obvious way of doing that quietly fails, and one small change repairs it.

**You need:** [[Adam, Step by Step]] and [[Ridge and Lasso]].

## Two ways to pull

**Add a penalty to the loss.** Put ½λw² in the loss, and the gradient gains a term λw. The optimiser then handles it like any other gradient.

**Shrink directly.** After the optimiser's step, multiply each weight by slightly less than 1.

For plain SGD these are the same thing. For years they were treated as the same thing everywhere.

## Why Adam breaks the first one

Adam divides each weight's gradient by its usual size. If the penalty is part of the gradient, the penalty gets divided as well. A weight with large gradients has its penalty divided by a large number, and hardly shrinks. The pull becomes weakest exactly where the weights are most active.

Watch it on two weights whose gradients are pure noise, one loud and one quiet. Nothing is being learned, so the only thing that should happen is a steady shrinking:

```python
import numpy as np

def train(decoupled, noise, lam=0.1, lr=0.001, steps=3000, copies=400):
    r = np.random.default_rng(0)
    w, m, v = np.ones(copies), np.zeros(copies), np.zeros(copies)
    for t in range(1, steps + 1):
        g = r.normal(0, noise, copies)
        if not decoupled:
            g = g + lam * w                                # the penalty goes through Adam
        m = 0.9 * m + 0.1 * g
        v = 0.999 * v + 0.001 * g * g
        w = w - lr * (m / (1 - 0.9 ** t)) / (np.sqrt(v / (1 - 0.999 ** t)) + 1e-8)
        if decoupled:
            w = w - lr * lam * w                           # the penalty is applied directly
    return w.mean()

print("starting weight 1.00, after 3,000 steps:")
for name, decoupled in (("penalty in the loss", False), ("decoupled (AdamW)", True)):
    print(f"  {name:20} loud gradients {train(decoupled, 10):.2f}   quiet gradients {train(decoupled, 0.1):.2f}")
print(f"  plain shrinking would give {(1 - 0.001 * 0.1) ** 3000:.2f}")
```

```output
starting weight 1.00, after 3,000 steps:
  penalty in the loss  loud gradients 0.97   quiet gradients 0.07
  decoupled (AdamW)    loud gradients 0.74   quiet gradients 0.74
  plain shrinking would give 0.74
```

With the penalty in the loss, the loud weight hardly shrank, and the quiet one all but vanished. The same λ meant two completely different things. Applied directly, both shrink by the same, predictable amount.

## The repaired rule

$$w \leftarrow w - \eta\left(\frac{\hat m}{\sqrt{\hat v}+\varepsilon} + \lambda w\right)$$

The pull stands outside the division. This is **AdamW**, by Loshchilov and Hutter ([2017](https://arxiv.org/abs/1711.05101)); the W is for weight decay. Besides being fairer, it makes the two settings easier to tune, because changing the learning rate no longer changes what λ does to each weight relative to the others.

## Not every weight

Decay is usually applied to weight **matrices** only. Biases and the scales inside normalisation layers are few, and pulling them to zero shifts or silences outputs without making the network any simpler.

```python no-run
import torch
from torch import nn

model = nn.Sequential(nn.Linear(10, 32), nn.LayerNorm(32), nn.ReLU(), nn.Linear(32, 1))
decay = [p for p in model.parameters() if p.ndim >= 2]          # weight matrices
plain = [p for p in model.parameters() if p.ndim < 2]           # biases and norm scales
optimiser = torch.optim.AdamW([{"params": decay, "weight_decay": 0.01},
                               {"params": plain, "weight_decay": 0.0}], lr=3e-4)
print(len(decay), "tensors with decay,", len(plain), "without")
```

```text
2 tensors with decay, 4 without
```

Forgetting this split is a common and quiet mistake: training still works, a little worse.

## How much?

Values from 0.01 to 0.1 are typical for Transformers. Too little does nothing. Too much, and the network cannot hold on to what it has learned, which shows as a **training** loss that stays high. In practice decay also keeps long runs stable, by stopping weights from growing without limit.

## Practise

<details><summary>In PyTorch, `Adam(weight_decay=0.01)` and `AdamW(weight_decay=0.01)` give different results. Why?</summary>
`Adam` adds the penalty to the gradient, where it is rescaled. `AdamW` shrinks the weights directly.
</details>

<details><summary>Why does the difference not exist for plain SGD?</summary>
SGD never divides by the gradient's size, so the penalty term passes through unchanged, and is simply a shrinking of the weight.
</details>

## Key terms

* **Weight decay:** pulling weights towards zero a little at every step.
* **Decoupled weight decay:** applying that pull directly, outside the optimiser's rescaling.
