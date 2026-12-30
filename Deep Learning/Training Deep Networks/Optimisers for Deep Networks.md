The optimiser turns gradients into weight changes. In practice the choice is mostly between **SGD with momentum** and **AdamW**.

**You need:** [[Momentum and Adam]] and [[Gradient Clipping]].

## The updates

| Optimiser | Keeps | Step |
| --- | --- | --- |
| SGD | nothing | η g |
| momentum | running direction v | η v |
| RMSProp | running g² | η g / √s |
| Adam | both, bias-corrected | η m̂ / (√v̂ + ε) |

## The narrow valley

Picture a long valley with steep sides. The gradient points mostly across it, so plain descent bounces from side to side and creeps along the floor. A step small enough not to overshoot the sides is far too small for the floor.

## Why adaptivity helps

A loss that is 1,000 times steeper in one direction than the other:

```python
import numpy as np
curve = np.array([1000.0, 1.0])
loss = lambda w: 0.5 * np.sum(curve * w ** 2)

def run(kind, lr, steps=100):
    w, m, v = np.array([1.0, 1.0]), np.zeros(2), np.zeros(2)
    for t in range(1, steps + 1):
        g = curve * w
        if kind == "sgd":
            w = w - lr * g
        elif kind == "momentum":
            m = 0.9 * m + g
            w = w - lr * m
        else:
            m = 0.9 * m + 0.1 * g
            v = 0.999 * v + 0.001 * g * g
            w = w - lr * (m / (1 - 0.9 ** t)) / (np.sqrt(v / (1 - 0.999 ** t)) + 1e-8)
    return loss(w)

for kind, lr in (("sgd", 0.0019), ("momentum", 0.0019), ("adam", 0.05)):
    print(f"{kind:9} lr {lr:<7} loss after 100 steps {run(kind, lr):.2e}")
```

```output
sgd       lr 0.0019  loss after 100 steps 3.42e-01
momentum  lr 0.0019  loss after 100 steps 2.03e-02
adam      lr 0.05    loss after 100 steps 8.88e-03
```

SGD's step is limited by the steep direction, so the flat one crawls. Momentum builds speed along it, and Adam rescales each direction by its own gradient size.

## Reading the three runs

After the same 100 steps, SGD is at 0.34, momentum at 0.020 and Adam at 0.0089. Adam ran with a different rate, so this compares reasonable settings, not identical ones. On real networks the ranking varies by task, which is why it is worth tuning the rate for whichever you use.

## The first two Adam steps

```python
g = np.array([1000.0, 1.0])              # the first gradient: one direction 1,000 times steeper
m, v = np.zeros(2), np.zeros(2)
for t in (1, 2):
    m = 0.9 * m + 0.1 * g
    v = 0.999 * v + 0.001 * g * g
    m_hat, v_hat = m / (1 - 0.9 ** t), v / (1 - 0.999 ** t)
    print(f"step {t}: m {np.round(m, 2)}  corrected {np.round(m_hat, 2)}  update {np.round(0.05 * m_hat / (np.sqrt(v_hat) + 1e-8), 4)}")
```

```output
step 1: m [100.    0.1]  corrected [1000.    1.]  update [0.05 0.05]
step 2: m [190.     0.19]  corrected [1000.    1.]  update [0.05 0.05]
```

Without the correction the first momentum value would be only a tenth of the gradient, because the running average starts at zero. Dividing by 1 − 0.9ᵗ removes that start-up bias. After dividing by √v̂, the steep and flat directions move by the **same** amount, 0.05. That is the whole trick: the size of the step comes from the learning rate, and the gradient mostly supplies the direction.

## The price of that trick

```python
for size in (100.0, 1.0, 0.001):
    g = np.array([size])
    update = 0.05 * g / (np.sqrt(g * g) + 1e-8)          # the first Adam step, after correction
    print(f"gradient {size:>7}: SGD step {0.05 * size:<8.5g} Adam step {update[0]:.4f}")
```

```output
gradient   100.0: SGD step 5        Adam step 0.0500
gradient     1.0: SGD step 0.05     Adam step 0.0500
gradient   0.001: SGD step 5e-05    Adam step 0.0500
```

A gradient of 0.001 may be pure noise, yet Adam's first step for it is as large as for a gradient of 100. Over later steps noisy directions average out in m, but near a minimum Adam can keep jittering, which is one reason the learning rate is usually decayed ([[Learning Rate Schedules and Warmup]]). The constant ε matters here too: it is what stops a gradient of nearly zero from being blown up to a full step.

## AdamW

Adding an L2 penalty to the gradient lets Adam's rescaling weaken the penalty for weights with large gradients. **AdamW** shrinks weights separately, outside the rescaling (Loshchilov and Hutter, [2017](https://arxiv.org/abs/1711.05101)):

$$w \leftarrow w - \eta\left(\frac{\hat m}{\sqrt{\hat v}+\varepsilon} + \lambda w\right)$$

## In PyTorch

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

## Choosing

* **AdamW:** the usual default, especially for Transformers; forgiving.
* **SGD with momentum:** often strong for vision, with a tuned schedule.
* Tune the **learning rate** first; it matters more than the optimiser.

Adam keeps two extra numbers per parameter, so it needs more memory than SGD.

## Sources

* Kingma and Ba, [Adam](https://arxiv.org/abs/1412.6980) (2014).

## Practise

<details><summary>Why exclude biases from weight decay?</summary>
They are few, do not cause the sensitivity decay is meant to limit, and shrinking them only biases the outputs.
</details>

## Key terms

* **Decoupled weight decay:** shrinking weights separately from the gradient step.
