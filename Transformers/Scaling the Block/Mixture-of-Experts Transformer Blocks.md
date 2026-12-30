Replace the single feed-forward layer with **several**, and use only a few for each token. The model holds many parameters but uses few per token.

**You need:** [[The Feed-Forward Sublayer]] and [[Mixture of Experts]].

![A router sends each token to two of four expert feed-forward layers and combines their outputs.](_figures/moe.svg)

## Why use experts

Making every token pass through a bigger layer costs compute in proportion. Choosing a few layers out of many adds capacity, more stored patterns, without adding compute per token.

## Routing, in code

```python
import numpy as np
rng = np.random.default_rng(0)
d, experts, top = 16, 8, 2
router = rng.normal(0, 0.5, (d, experts))
W1 = rng.normal(0, 0.25, (experts, d, 4 * d))
W2 = rng.normal(0, 0.12, (experts, 4 * d, d))

x = rng.normal(size=(1000, d))                              # 1,000 tokens
logits = x @ router
chosen = np.argsort(logits, axis=1)[:, -top:]               # the two best experts per token
picked = np.take_along_axis(logits, chosen, 1)
weight = np.exp(picked) / np.exp(picked).sum(1, keepdims=True)

out = np.zeros_like(x)
for e in range(experts):
    token, slot = np.nonzero(chosen == e)
    out[token] += weight[token, slot, None] * (np.maximum(x[token] @ W1[e], 0) @ W2[e])

print("tokens per expert:", np.bincount(chosen.ravel(), minlength=experts).tolist())
print(f"parameters held {W1.size + W2.size:,}; used per token {(W1.size + W2.size) * top // experts:,}")
```

```output
tokens per expert: [257, 224, 209, 302, 269, 264, 237, 238]
parameters held 16,384; used per token 4,096
```

The load is uneven. Training adds a **balancing** term so that some experts are not swamped while others idle.

```bench
id: moe-router
title: Send tokens to experts
fallback: Change which experts are chosen and watch how the load is shared.
```

## Reading the load

Eight experts and 1,000 tokens with two choices each would give 250 apiece; the run ranges from 209 to 302. A token sent to a busy device waits, so the busiest expert sets the pace. The balancing term nudges the router, at some cost to letting it choose freely.

## Costs

All experts must sit in memory, so it saves computation, not storage. Experts usually live on different devices, so tokens must be shipped to them. Examples: [Switch Transformer](https://arxiv.org/abs/2101.03961) (one expert per token), [Mixtral](https://arxiv.org/abs/2401.04088) (two of eight).

## Practise

<details><summary>Do experts each learn a human topic?</summary>
Not usually in a clean way; routing often follows low-level patterns of the tokens.
</details>

## Key terms

* **Router (gate):** the small layer that picks experts.
