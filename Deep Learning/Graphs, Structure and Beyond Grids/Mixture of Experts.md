A **mixture of experts** holds several sub-networks and a **router** that picks a few for each input. The model can be large while each input uses only part of it.

**You need:** [[The Multilayer Feedforward Network]] and [[Softmax and Cross-Entropy in Practice]].

![A router sends an input to one of four experts; only that expert computes.](_figures/moe.svg)

## The clinic picture

A receptionist sends each patient to the one or two doctors who handle that kind of problem. The clinic knows much more than any single visit uses.

## The computation

The router scores the experts, a softmax turns scores into weights, and only the top k run:

$$y = \sum_{i \in \text{top-}k} g_i(x)\, E_i(x)$$

```bench
id: moe-routing
title: Route an input
fallback: Change router scores and the number of experts used and see which compute.
```

## Watch specialisation appear

The target is a different straight line in each quarter of the input range. Four experts that can only draw **lines**, and a router:

```python
import numpy as np
rng = np.random.default_rng(0)
x = rng.uniform(0, 4, 800)
region = x.astype(int)
y = np.choose(region, [2 * x, 4 - 2 * (x - 1), -1 + 3 * (x - 2), 3 - 3 * (x - 3)])
F = np.c_[x - 2, np.ones_like(x)]

single = np.linalg.lstsq(F, y, rcond=None)[0]
print(f"one expert (a line): error {np.mean((F @ single - y) ** 2):.3f}")

def softmax(z):
    e = np.exp(z - z.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True)

best = None
for seed in range(10):                                     # routing has bad local optima
    r = np.random.default_rng(seed)
    W, R = r.normal(0, 1, (2, 4)), r.normal(0, 1, (2, 4))
    for _ in range(4000):
        g, out = softmax(F @ R), F @ W
        # how responsible is each expert for each point?
        fit = g * np.exp(-(out - y[:, None]) ** 2 / 0.5) + 1e-12
        h = fit / fit.sum(1, keepdims=True)
        W += 0.1 * F.T @ (h * (y[:, None] - out)) / len(x)
        R += 0.5 * F.T @ (h - g) / len(x)
    g, out = softmax(F @ R), F @ W
    err = np.mean((out[np.arange(800), g.argmax(1)] - y) ** 2)      # only one expert runs
    if best is None or err < best[0]:
        best = (err, g.argmax(1))

print(f"four experts, one used per input: error {best[0]:.3f}")
for q in range(4):
    print(f"inputs in [{q}, {q + 1}): experts chosen {np.bincount(best[1][region == q], minlength=4)}")
```

```output
one expert (a line): error 1.319
four experts, one used per input: error 0.036
inputs in [0, 1): experts chosen [190   0   0   0]
inputs in [1, 2): experts chosen [  1   0   0 192]
inputs in [2, 3): experts chosen [  0   0 202   1]
inputs in [3, 4): experts chosen [  0 199  15   0]
```

Nobody told the experts which region to take.

## Reading the routing table

A single line cannot follow four different slopes (error 1.319); four lines chosen by the router can (0.036). The counts show each quarter of the range going almost entirely to one expert, a division the training found by itself. In larger models the specialisation is usually much less tidy.

## In large language models

The feed-forward part of each [[Transformers|Transformer]] block is replaced by experts, and each **token** is routed separately ([Shazeer and others, 2017](https://arxiv.org/abs/1701.06538); [Switch Transformer, 2021](https://arxiv.org/abs/2101.03961); [Mixtral, 2024](https://arxiv.org/abs/2401.04088), which uses 2 of 8).

| Gain | Cost |
| --- | --- |
| more parameters for the same compute per token | all experts must still be stored |
| can be spread across devices | communication between devices |
| | the router can overload some experts, so **balancing** terms are added |

## Practise

<details><summary>Does an MoE with 8 experts, 2 active, save memory?</summary>
No. It saves computation; the weights of all experts must be held.
</details>

## Key terms

* **Router:** the part that decides which experts run.
