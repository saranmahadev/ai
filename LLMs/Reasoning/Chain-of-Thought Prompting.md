Ask for the answer alone and a model must get there in one step. Let it **write intermediate steps** first, and each step only has to be a small one.

**You need:** [[Prompting and In-Context Learning]].

![Answering directly is one large jump; writing steps is a chain of small ones, each reading the last.](_figures/steps.svg)

## The same network, twice

Add 8 digits modulo 10. One tiny Transformer must answer immediately; an identical one writes the running totals first:

```python no-run
import torch
from torch import nn
import torch.nn.functional as F

torch.manual_seed(0)
K = 8                                  # digits to add up, modulo 10
BOS = 10                               # separator

class Tiny(nn.Module):
    def __init__(self):
        super().__init__()
        self.tok, self.pos = nn.Embedding(11, 64), nn.Embedding(2 * K + 2, 64)
        layer = nn.TransformerEncoderLayer(64, 4, 128, dropout=0.0, batch_first=True, norm_first=True)
        self.body = nn.TransformerEncoder(layer, 3, enable_nested_tensor=False)
        self.out = nn.Linear(64, 11)

    def forward(self, x):
        n = x.shape[1]
        mask = torch.ones(n, n, dtype=torch.bool).triu(1)
        return self.out(self.body(self.tok(x) + self.pos(torch.arange(n)), mask=mask))

def batch(n, steps):
    digits = torch.randint(0, 10, (n, K))
    totals = digits.cumsum(1) % 10
    target = totals if steps else totals[:, -1:]
    return torch.cat([digits, torch.full((n, 1), BOS), target], 1)

def train(steps, updates=3000):
    model = Tiny()
    opt = torch.optim.AdamW(model.parameters(), lr=2e-3)
    for _ in range(updates):
        x = batch(128, steps)
        loss = F.cross_entropy(model(x[:, :-1])[:, K:].flatten(0, 1), x[:, K + 1:].flatten())
        opt.zero_grad(); loss.backward(); opt.step()
    return model

@torch.no_grad()
def accuracy(model, steps):
    x = batch(2000, steps)
    seq = x[:, :K + 1]
    while seq.shape[1] < x.shape[1]:
        seq = torch.cat([seq, model(seq)[:, -1].argmax(1, keepdim=True)], 1)
    return (seq[:, -1] == x[:, -1]).float().mean().item()

for name, steps in (("answer only", False), ("running totals first", True)):
    for updates in (500, 1500, 3000):
        torch.manual_seed(0)
        print(f"{name:22} after {updates:4} updates: {accuracy(train(steps, updates), steps):5.0%}")
```

```text
answer only            after  500 updates:   10%
answer only            after 1500 updates:   10%
answer only            after 3000 updates:   10%
running totals first   after  500 updates:  100%
running totals first   after 1500 updates:  100%
running totals first   after 3000 updates:  100%
```

Answering directly stays at chance. With the steps written, every step is a single addition of two numbers, both visible in the text.

**Why:** a network does a fixed amount of computation per token. Each written token buys more computation, and the page serves as working memory.

## Reading the experiment

Both networks have the same size and the same 3,000 updates. The one that must answer at once never leaves 10%, which for a digit is guessing. The one that writes running totals is perfect after 500. The difference is not knowledge but **how much can be done in one step**. A sum of eight digits is too much for this small model in a single pass, and easy as seven additions.

For large models the same applies to multi-step problems, and barely at all to recall of a single fact.

## With language models

[Few worked examples](https://arxiv.org/abs/2201.11903) in the prompt, or simply "[let's think step by step](https://arxiv.org/abs/2205.11916)", markedly improved arithmetic and logic in large models. It costs more tokens and time, and helps little on questions that need no steps.

```bench
id: cot-vs-direct
title: With and without steps
fallback: Compare a direct answer with a worked one on multi-step problems.
```

## The steps are not a confession

Written reasoning may not reflect what determined the answer: models given a biased hint often follow it without mentioning it ([Turpin and others, 2023](https://arxiv.org/abs/2305.04388)). See [[Reasoning Models and Verifiable Rewards]].

## Practise

<details><summary>Why can a wrong intermediate step be fatal?</summary>
Every later step reads it and builds on it.
</details>

## Key terms

* **Chain of thought:** intermediate reasoning written before the answer.
