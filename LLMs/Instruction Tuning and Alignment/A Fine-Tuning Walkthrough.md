The whole process on a model small enough to train in a minute: pretrain it on facts, teach it to answer questions, and test what carried over.

**You need:** [[Supervised Fine-Tuning (SFT)]] and [[Instruction Dataset Construction]].

## The plan

* **Pretraining text:** 20 capital cities, each stated in several ways.
* **Instruction examples:** question and answer, for **only 12** of them.
* **The test:** ask about the 8 cities that never appeared in an instruction example.

## Predict before reading

The model has learned 20 capitals as plain statements. It is then shown the question-and-answer format on 12 of them. Will it answer the other 8? What happens if it is tuned much harder? What if it never saw the plain statements?

## The program

```python no-run
import copy, random
import torch
from torch import nn
import torch.nn.functional as F

torch.manual_seed(0); random.seed(0)
CAPITALS = dict(pair.split(":") for pair in
    "paris:france rome:italy cairo:egypt lima:peru oslo:norway tokyo:japan delhi:india "
    "quito:ecuador dublin:ireland athens:greece madrid:spain berlin:germany ottawa:canada "
    "hanoi:vietnam nairobi:kenya lisbon:portugal vienna:austria warsaw:poland bern:switzerland seoul:korea".split())
CITIES = list(CAPITALS)
TRAIN, TEST = CITIES[:12], CITIES[12:]                     # instruction examples cover only 12 cities

TEMPLATES = ["{c} is the capital of {n} .", "people in {n} often visit {c} .", "{c} , in {n} , is a busy city .",
             "the country that has {c} is {n} .", "which country has {c} ? it is {n} .", "{n} has the city {c} ."]
pretrain = [t.format(c=c, n=n) for c, n in CAPITALS.items() for t in TEMPLATES]
question = lambda c: f"user : which country has {c} ? bot :"
sft = [f"{question(c)} {CAPITALS[c]} ." for c in TRAIN]

words = sorted({w for s in pretrain + sft + [question(c) for c in CITIES] for w in s.split()})
stoi = {w: i for i, w in enumerate(words)}
encode = lambda s: [stoi[w] for w in s.split()]

class Tiny(nn.Module):
    def __init__(self):
        super().__init__()
        self.tok, self.pos = nn.Embedding(len(words), 64), nn.Embedding(16, 64)
        layer = nn.TransformerEncoderLayer(64, 4, 128, dropout=0.0, batch_first=True, norm_first=True)
        self.body = nn.TransformerEncoder(layer, 2, enable_nested_tensor=False)
        self.out = nn.Linear(64, len(words))

    def forward(self, ids):
        n = ids.shape[1]
        mask = torch.ones(n, n, dtype=torch.bool).triu(1)
        return self.out(self.body(self.tok(ids) + self.pos(torch.arange(n)), mask=mask))

def train(model, sentences, steps, lr, answer_only=False):
    opt = torch.optim.AdamW(model.parameters(), lr=lr)
    for _ in range(steps):
        batch = [encode(s) for s in random.sample(sentences, min(8, len(sentences)))]
        width = max(map(len, batch))
        x = torch.tensor([b + [0] * (width - len(b)) for b in batch])
        target = torch.full((len(batch), width - 1), -100)          # -100 means "no loss here"
        for i, b in enumerate(batch):
            first = b.index(stoi["bot"]) + 1 if answer_only else 0  # SFT: score only the reply
            target[i, first:len(b) - 1] = x[i, first + 1:len(b)]
        loss = F.cross_entropy(model(x[:, :-1]).flatten(0, 1), target.flatten())
        opt.zero_grad(); loss.backward(); opt.step()

@torch.no_grad()
def answer(model, city):
    return words[model(torch.tensor([encode(question(city))]))[0, -1].argmax()]

def score(model, cities):
    return f"{sum(answer(model, c) == CAPITALS[c] for c in cities):2}/{len(cities)}"

@torch.no_grad()
def knows(model):
    """Does it still complete the pretraining-style sentence?"""
    return f"{sum(words[model(torch.tensor([encode(f'the country that has {c} is')]))[0, -1].argmax()] == CAPITALS[c] for c in CITIES):2}/20"

base = Tiny()
train(base, pretrain, 1500, 3e-3)
gentle, harsh, scratch = copy.deepcopy(base), copy.deepcopy(base), Tiny()
random.seed(1); train(gentle, sft, 100, 3e-4, answer_only=True)
random.seed(1); train(harsh, sft, 60, 3e-3, answer_only=True)
train(scratch, sft, 700, 3e-3, answer_only=True)

print("model                      asked: trained cities  unseen cities  still knows the facts")
for name, model in (("base (pretrained only)", base), ("tuned gently", gentle), ("tuned hard", harsh), ("instructions only", scratch)):
    print(f"{name:26} {score(model, TRAIN):>14} {score(model, TEST):>14} {knows(model):>18}")
```

```text
model                      asked: trained cities  unseen cities  still knows the facts
base (pretrained only)               0/12            0/8              20/20
tuned gently                        12/12            4/8              20/20
tuned hard                          12/12            1/8              14/20
instructions only                   12/12            0/8               1/20
```

## What it shows

* The **base** model knows every fact and answers no questions: it does not know the format.
* **Gentle** tuning teaches the format and lets some pretrained knowledge through to unseen questions.
* **Hard** tuning memorises the examples, carries over less, and **damages** facts it had: forgetting.
* **Instructions only** learns the examples and nothing else.

A toy, with one run of each. The lessons match what is seen at scale.

## What the four rows teach

The key row is the second against the fourth. With the same instruction examples, the model that had pretraining answers 4 of 8 unseen cities and the one without answers none: the facts came from **pretraining**, and tuning only built a way to reach them. Even gentle tuning reaches just half of them, so a fact being in the weights does not guarantee it comes out when asked a new way.

## The same steps for a real model

1. Choose a base or instruct model and keep its chat template.
2. Build training and held-out examples.
3. Start with [[LoRA and QLoRA|LoRA]] and a low learning rate.
4. Compare with the untuned model **and** with a good prompt. Tuning is not always worth it.
5. Check what got worse, not only what got better.

## Practise

<details><summary>Why hold out whole cities rather than just rephrasings?</summary>
To see whether knowledge from pretraining is used, not whether examples were memorised.
</details>

## Key terms

* **Held-out set:** examples never used in training.
