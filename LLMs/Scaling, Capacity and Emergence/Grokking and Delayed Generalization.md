Sometimes a network memorises its training set, and **long afterwards** suddenly generalises. This is **grokking**.

**You need:** [[Emergent Abilities and Capability Jumps]].

## Watch it happen

Addition modulo 53, training on 40% of all sums:

```python no-run
import torch
from torch import nn

torch.manual_seed(0)
P = 53
pairs = torch.cartesian_prod(torch.arange(P), torch.arange(P))
answers = (pairs[:, 0] + pairs[:, 1]) % P
order = torch.randperm(len(pairs))
train, test = order[: len(pairs) * 2 // 5], order[len(pairs) * 2 // 5:]      # learn from 40% of all sums

embed = nn.Embedding(P, 64)
net = nn.Sequential(nn.Linear(128, 256), nn.ReLU(), nn.Linear(256, P))
params = [*embed.parameters(), *net.parameters()]
opt = torch.optim.AdamW(params, lr=2e-3, weight_decay=1.0, betas=(0.9, 0.98))

def accuracy(index):
    with torch.no_grad():
        return (net(embed(pairs[index]).flatten(1)).argmax(1) == answers[index]).float().mean().item()

print("  step  seen sums  unseen sums")
for step in range(1, 6001):
    loss = nn.functional.cross_entropy(net(embed(pairs[train]).flatten(1)), answers[train])
    opt.zero_grad(); loss.backward(); opt.step()
    if step in (50, 100, 200, 500, 1000, 2000, 4000, 6000):
        print(f"{step:6}  {accuracy(train):9.0%}  {accuracy(test):11.0%}")
```

```text
  step  seen sums  unseen sums
    50        93%           0%
   100       100%           0%
   200       100%           0%
   500       100%           0%
  1000       100%           0%
  2000       100%           2%
  4000       100%          62%
  6000       100%         100%
```

Perfect on seen sums almost immediately, **0% on unseen** for a long time, then 100%.

## Reading the run

Training accuracy is perfect by step 100. A normal reading would be: memorised, overfitting, stop. Unseen accuracy stays at 0% until about step 2,000 and reaches 100% by 6,000. Early stopping on a short patience would have missed it.

Note what did **not** change: the training data and its accuracy. What changed was inside the network, pushed by weight decay, which is why removing weight decay typically delays or prevents the effect in such tasks. It does not follow that every overfit model will grok if trained long enough.

## Why

A memorising solution is found first. Weight decay keeps pushing towards smaller weights, and a solution that uses the structure of the problem is smaller, so it gradually takes over. In modular addition the learned solution turns out to use trigonometric identities ([Nanda and others, 2023](https://arxiv.org/abs/2301.05217)).

Discovered by [Power and others (2022)](https://arxiv.org/abs/2201.02177). It is seen mainly on small algorithmic tasks; how much it matters for large language models is unclear.

## Practise

<details><summary>What would early stopping on validation accuracy have done here?</summary>
Stopped long before the model generalised.
</details>

## Key terms

* **Weight decay:** a pull towards small weights during training.
