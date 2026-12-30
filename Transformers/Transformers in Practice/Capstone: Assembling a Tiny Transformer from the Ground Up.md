One program that uses the pieces of this course: a BPE tokenizer, rotary positions, RMSNorm, gated feed-forward layers, tied weights and a KV cache. It trains, then generates.

**You need:** [[Byte Pair Encoding]], [[Relative Position and RoPE]], [[RMSNorm vs LayerNorm]], [[Modern Feed-Forward Variants: SwiGLU and GeGLU]], [[Weight Tying]] and [[KV-Caching for Autoregressive Inference]].

## The data

Sentences from a tiny grammar where the verb must agree with a subject several words back, and each animal has its own food.

## Predict first

The loss starts near the logarithm of the vocabulary size. What value would that be for 24 tokens? And can the loss reach zero on this data?

## The program

```python no-run
import random
from collections import Counter
import torch
from torch import nn
import torch.nn.functional as F

torch.manual_seed(0); random.seed(0)
FOOD = {"dog": "meat", "cat": "fish", "bird": "seed", "cow": "grass", "bee": "nectar"}
PLACE = ["house", "river", "barn", "tree"]

def sentence():
    animal, place, plural = random.choice(list(FOOD)), random.choice(PLACE), random.random() < 0.5
    subject, verb = (animal + "s", "eat") if plural else (animal, "eats")
    return f"the {subject} near the {place} {verb} {FOOD[animal]} . "

# ---- tokenizer: byte pair encoding
def merge(symbols, pair):
    out, i = [], 0
    while i < len(symbols):
        if symbols[i:i + 2] == pair:
            out.append(pair[0] + pair[1]); i += 2
        else:
            out.append(symbols[i]); i += 1
    return out

corpus = [sentence() for _ in range(4000)]
words = Counter(w for s in corpus for w in s.split())
split = {w: list(w) + ["_"] for w in words}
rules = []
for _ in range(80):
    pairs = Counter()
    for w, n in words.items():
        for pair in zip(split[w], split[w][1:]):
            pairs[pair] += n
    if not pairs:
        break
    best = list(max(pairs, key=lambda p: (pairs[p], p)))
    rules.append(best)
    split = {w: merge(s, best) for w, s in split.items()}
vocab = sorted({t for s in split.values() for t in s})
stoi = {t: i for i, t in enumerate(vocab)}
encode = lambda text: [stoi[t] for w in text.split() for t in split[w]]
decode = lambda ids: "".join(vocab[i] for i in ids).replace("_", " ").strip()
data = torch.tensor([i for s in corpus for i in encode(s)])

# ---- model: RMSNorm, rotary attention, SwiGLU, tied weights
D, HEADS, KV_HEADS, T = 64, 4, 2, 32
HEAD = D // HEADS

def rotate(x, start):                                    # x: (batch, heads, length, HEAD)
    pos = torch.arange(start, start + x.shape[2])
    angle = pos[:, None] * 10000.0 ** (-torch.arange(0, HEAD, 2) / HEAD)
    cos, sin = angle.cos(), angle.sin()
    a, b = x[..., 0::2], x[..., 1::2]
    return torch.stack([a * cos - b * sin, a * sin + b * cos], -1).flatten(-2)

class Block(nn.Module):
    def __init__(self):
        super().__init__()
        self.n1, self.n2 = nn.RMSNorm(D), nn.RMSNorm(D)
        self.q, self.k, self.v = nn.Linear(D, D, False), nn.Linear(D, KV_HEADS * HEAD, False), nn.Linear(D, KV_HEADS * HEAD, False)
        self.o = nn.Linear(D, D, False)
        self.gate, self.up, self.down = nn.Linear(D, 170, False), nn.Linear(D, 170, False), nn.Linear(170, D, False)

    def forward(self, x, cache=None):
        B, n, _ = x.shape
        h = self.n1(x)
        start = 0 if cache is None or "k" not in cache else cache["k"].shape[2]
        q = rotate(self.q(h).view(B, n, HEADS, HEAD).transpose(1, 2), start)
        k = rotate(self.k(h).view(B, n, KV_HEADS, HEAD).transpose(1, 2), start)
        v = self.v(h).view(B, n, KV_HEADS, HEAD).transpose(1, 2)
        if cache is not None:
            if "k" in cache:
                k, v = torch.cat([cache["k"], k], 2), torch.cat([cache["v"], v], 2)
            cache["k"], cache["v"] = k, v
        k, v = (t.repeat_interleave(HEADS // KV_HEADS, 1) for t in (k, v))
        scores = q @ k.transpose(-2, -1) / HEAD ** 0.5
        future = torch.arange(k.shape[2])[None, :] > torch.arange(start, start + n)[:, None]
        a = scores.masked_fill(future, float("-inf")).softmax(-1)
        x = x + self.o((a @ v).transpose(1, 2).reshape(B, n, D))
        h = self.n2(x)
        return x + self.down(F.silu(self.gate(h)) * self.up(h))

class Model(nn.Module):
    def __init__(self):
        super().__init__()
        self.embed = nn.Embedding(len(vocab), D)
        nn.init.normal_(self.embed.weight, std=D ** -0.5)
        self.blocks = nn.ModuleList(Block() for _ in range(2))
        self.norm = nn.RMSNorm(D)

    def forward(self, ids, caches=None):
        x = self.embed(ids)
        for i, block in enumerate(self.blocks):
            x = block(x, None if caches is None else caches[i])
        return self.norm(x) @ self.embed.weight.T         # tied weights

model = Model()
print(f"vocabulary {len(vocab)} tokens, {sum(p.numel() for p in model.parameters()):,} parameters")
opt = torch.optim.AdamW(model.parameters(), lr=3e-3, weight_decay=0.01)
for step in range(1, 601):
    i = torch.randint(0, len(data) - T - 1, (32,))
    x = torch.stack([data[j:j + T] for j in i]); y = torch.stack([data[j + 1:j + T + 1] for j in i])
    loss = F.cross_entropy(model(x).flatten(0, 1), y.flatten())
    opt.zero_grad(); loss.backward(); opt.step()
    if step in (1, 100, 600):
        print(f"step {step:3}  loss {loss.item():.3f}")

# ---- generate with a KV cache
@torch.no_grad()
def generate(prompt, new=4, cached=True):
    ids = encode(prompt)
    caches = [{}, {}]
    logits = model(torch.tensor([ids]), caches if cached else None)
    out = []
    for _ in range(new):
        token = int(logits[0, -1].argmax())
        out.append(token); ids = ids + [token]
        logits = model(torch.tensor([[token]]), caches) if cached else model(torch.tensor([ids]))
    return out

verb_right = food_right = total = 0
for animal in FOOD:
    for place in PLACE:
        for subject, verb in ((animal, "eats"), (animal + "s", "eat")):
            text = decode(generate(f"the {subject} near the {place}", new=2))
            total += 1
            verb_right += text.split()[0] == verb
            food_right += text.split()[-1] == FOOD[animal]
print(f"check over {total} openings: verb agrees {verb_right}, right food {food_right}")
print("the cows near the river →", decode(generate("the cows near the river", new=3)))
print("cache matches no cache:", generate("the dog near the barn") == generate("the dog near the barn", cached=False))
```

```text
vocabulary 24 tokens, 91,712 parameters
step   1  loss 4.480
step 100  loss 0.505
step 600  loss 0.501
check over 40 openings: verb agrees 40, right food 40
the cows near the river → eat grass .
cache matches no cache: True
```

## Reading the result

* The tokenizer made whole words into single tokens, so sequences are short.
* **Agreement** and **food** need information from several tokens back: attention supplies it.
* Generation with the cache gives the **same** tokens as recomputing everything.

It is a toy: the grammar has a handful of words. The architecture is that of far larger models.

## Why the loss stops at 0.5

The first loss is above ln 24 ≈ 3.18, the value for guessing evenly: freshly initialised weights can be confidently wrong. It then levels off near 0.50 and stays there, because parts of each sentence are chosen at random, such as which animal appears, and no model can predict a coin toss. The check that matters is on the parts the grammar **does** determine, where it scores 40 out of 40.

## Try it yourself

1. Remove the RoPE rotation and predict what happens to agreement.
2. Use one key–value head (multi-query).
3. Add temperature sampling in place of taking the top token.

## Practise

<details><summary>Why check the cache against the uncached model?</summary>
Cache bugs give plausible but wrong text, which is hard to notice by reading it.
</details>

## Key terms

* **Greedy decoding:** always taking the most probable token.
