A **GPT** is a stack of blocks of causal self-attention and feed-forward layers, trained to predict the next token. This one has about 160,000 parameters and trains on a laptop.

**You need:** [[Self-Attention from Scratch]], [[Multi-Head Attention]], [[Positional Encoding]], [[Layer Normalization]], [[Residual and Skip Connections]] and [[Language Models from N-grams to Networks]].

![Token and position vectors go through repeated blocks of attention and feed-forward layers, then a linear layer over the vocabulary.](_figures/gpt.svg)

## A task with a real test

Sentences where the verb must agree with a subject several words back: "the **dog** near the cats **is** tired". A model that looks only at recent words gets this wrong.

## Follow one token

A character id becomes a vector, gets its position added, passes through the blocks, where it gathers information from earlier characters and processes it, and ends as one score per character in the vocabulary. The highest scores are the likely next characters.

## The whole program

```python no-run
import random
import torch
from torch import nn
import torch.nn.functional as F

torch.manual_seed(0); random.seed(0)
NOUNS = ["dog", "cat", "bird", "fox", "cow", "pig"]
PREP = ["near", "behind", "beside", "with"]
ADJ = ["tired", "happy", "small", "quick", "old"]

def sentence():
    one, two = random.choice(NOUNS), random.choice(NOUNS)
    plural, other = random.random() < 0.5, random.random() < 0.5
    subject = one + ("s" if plural else "")
    return (f"the {subject} {random.choice(PREP)} the {two + ('s' if other else '')}",
            "are" if plural else "is", f"{random.choice(ADJ)}. ")

text = "".join(f"{a} {v} {c}" for a, v, c in (sentence() for _ in range(20000)))
chars = sorted(set(text)); stoi = {c: i for i, c in enumerate(chars)}
data = torch.tensor([stoi[c] for c in text])
T, width = 96, 64

class Block(nn.Module):
    def __init__(self, heads=4):
        super().__init__()
        self.heads = heads
        self.norm1, self.norm2 = nn.LayerNorm(width), nn.LayerNorm(width)
        self.qkv, self.out = nn.Linear(width, 3 * width), nn.Linear(width, width)
        self.ff = nn.Sequential(nn.Linear(width, 4 * width), nn.GELU(), nn.Linear(4 * width, width))

    def forward(self, x):
        B, n, _ = x.shape
        q, k, v = (t.view(B, n, self.heads, -1).transpose(1, 2) for t in self.qkv(self.norm1(x)).chunk(3, -1))
        scores = q @ k.transpose(-2, -1) / (q.shape[-1] ** 0.5)
        future = torch.ones(n, n, dtype=torch.bool).triu(1)
        a = scores.masked_fill(future, float("-inf")).softmax(-1)
        x = x + self.out((a @ v).transpose(1, 2).reshape(B, n, width))      # attention, added back
        return x + self.ff(self.norm2(x))                                    # feed-forward, added back

class GPT(nn.Module):
    def __init__(self, layers=3):
        super().__init__()
        self.tok, self.pos = nn.Embedding(len(chars), width), nn.Embedding(T, width)
        self.blocks = nn.Sequential(*[Block() for _ in range(layers)])
        self.norm, self.head = nn.LayerNorm(width), nn.Linear(width, len(chars))

    def forward(self, idx):
        x = self.tok(idx) + self.pos(torch.arange(idx.shape[1]))
        return self.head(self.norm(self.blocks(x)))

model = GPT()
print("parameters:", sum(p.numel() for p in model.parameters()))
optimiser = torch.optim.AdamW(model.parameters(), lr=3e-3, weight_decay=0.01)

for step in range(1, 1501):
    starts = torch.randint(0, len(data) - T - 1, (32,))
    x = torch.stack([data[i:i + T] for i in starts])
    y = torch.stack([data[i + 1:i + T + 1] for i in starts])
    loss = F.cross_entropy(model(x).flatten(0, 1), y.flatten())
    optimiser.zero_grad(); loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); optimiser.step()
    if step in (1, 250, 1500):
        print(f"step {step:4}  loss {loss.item():.3f}")

@torch.no_grad()
def agreement(n=500):
    right = 0
    for _ in range(n):
        start, verb, _ = sentence()
        ids = torch.tensor([[stoi[c] for c in start + " "]])
        logits = model(ids)[0, -1]
        right += (logits[stoi["a"]] > logits[stoi["i"]]).item() == (verb == "are")
    return right / n

print(f"verb agrees with subject: {agreement():.3f}")

@torch.no_grad()
def generate(prompt, length=60):
    ids = [stoi[c] for c in prompt]
    for _ in range(length):
        probs = model(torch.tensor([ids[-T:]]))[0, -1].softmax(-1)
        ids.append(torch.multinomial(probs, 1).item())
    return "".join(chars[i] for i in ids)

torch.manual_seed(1)
print(generate("the foxs near the pig "))
```

```text
parameters: 159449
step    1  loss 3.335
step  250  loss 0.292
step 1500  loss 0.256
verb agrees with subject: 1.000
the foxs near the pig are old. the dogs behind the birds are old. the cows with th
```

## What to notice

* The loss cannot reach zero: nouns and adjectives are chosen at random. What **can** be learned is spelling, word order and agreement.
* Agreement needs attention to the subject, past a second noun that often has the other number.
* (The toy grammar writes "foxs"; the model copies what it is shown.)

## Reading the result

The loss falls from 3.34, about ln of the number of characters, to 0.256 and barely moves after step 250. Agreement is measured separately, on 100% correct verbs, because a low loss could come from spelling alone. Always design a test for the ability you care about.

## Experiments

Set `layers` to 1. Remove the position embedding. Remove the causal mask, and explain why the training loss becomes suspiciously low while generation fails.

## From this to large models

The same recipe with tokens in place of characters, thousands of times the width, depth and data, then further training to follow instructions. Those are the [[Transformers]] and [[LLMs]] courses. A compact reference implementation: [nanoGPT](https://github.com/karpathy/nanoGPT).

## Practise

<details><summary>Without the causal mask, what does the model learn to do during training?</summary>
Copy the next character from the input, which is useless when generating.
</details>

## Key terms

* **Block:** attention and feed-forward, each with normalisation and a skip connection.
