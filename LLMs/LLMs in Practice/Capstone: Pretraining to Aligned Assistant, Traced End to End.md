One model through every training stage: pretraining, supervised fine-tuning, preference optimisation, then deployment. It runs in a minute or two on a laptop.

**You need:** [[A Fine-Tuning Walkthrough]], [[Direct Preference Optimization (DPO)]] and [[Cost and Latency of LLM APIs]].

![Pretraining, then supervised fine-tuning, then preference optimisation, then serving.](_figures/stages.svg)

## Predict first

After preference training for politeness, what happens to accuracy on cities that never appeared in an instruction example? Does a stronger push change your answer?

## The program

20 capitals are stated in pretraining text. Instruction examples use 12 of them and give a short reply. Preference pairs favour the polite reply "it is france ." over "france .".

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
sft_data = [f"{question(c)} {CAPITALS[c]} ." for c in TRAIN]

words = sorted({w for s in pretrain + sft_data + [question(c) for c in CITIES] for w in s.split()})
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

def log_prob(model, prompt, reply):
    """Log-probability of a whole reply, given its prompt."""
    ids = torch.tensor([encode(prompt + " " + reply)])
    start = len(encode(prompt))
    return model(ids[:, :-1]).log_softmax(-1)[0, start - 1:].gather(1, ids[0, start:, None]).sum()

def dpo(model, cities, beta, steps=150):
    """Prefer the polite reply "it is france ." to the short "france ." without any reward model."""
    reference = copy.deepcopy(model).requires_grad_(False)
    opt = torch.optim.AdamW(model.parameters(), lr=3e-4)
    for _ in range(steps):
        losses = []
        for c in random.sample(cities, 8):
            q, good, bad = question(c), f"it is {CAPITALS[c]} .", f"{CAPITALS[c]} ."
            margin = (log_prob(model, q, good) - log_prob(reference, q, good)) - (log_prob(model, q, bad) - log_prob(reference, q, bad))
            losses.append(-F.logsigmoid(beta * margin))
        loss = torch.stack(losses).mean()
        opt.zero_grad(); loss.backward(); opt.step()

@torch.no_grad()
def reply(model, city):
    ids, out = encode(question(city)), []
    while len(out) < 6 and (not out or out[-1] != "."):
        ids.append(model(torch.tensor([ids]))[0, -1].argmax().item())
        out.append(words[ids[-1]])
    return " ".join(out)

def report(name, model, cities):
    replies = [reply(model, c) for c in cities]
    right = sum(CAPITALS[c] in r.split() for c, r in zip(cities, replies))
    polite = sum(r.startswith("it is") for r in replies)
    print(f"{name:11} correct {right:2}/{len(cities)}   polite {polite:2}/{len(cities)}   e.g. {replies[0]!r}")

base = Tiny()
train(base, pretrain, 1500, 3e-3)                        # stage 1: every next token counts
sft = copy.deepcopy(base)
random.seed(1); train(sft, sft_data, 100, 3e-4, answer_only=True)     # stage 2: only the reply counts
gentle, strong = copy.deepcopy(sft), copy.deepcopy(sft)  # stage 3: preferences, two settings
random.seed(2); dpo(gentle, TRAIN, beta=0.5)
random.seed(2); dpo(strong, TRAIN, beta=0.05)

for title, cities in (("cities used in instruction examples", TRAIN), ("cities never used in them", TEST)):
    print(title)
    for name, model in (("pretrained", base), ("+ SFT", sft), ("DPO β=0.5", gentle), ("DPO β=0.05", strong)):
        report(name, model, cities)
```

```text
cities used in instruction examples
pretrained  correct  0/12   polite  0/12   e.g. '.'
+ SFT       correct 12/12   polite  0/12   e.g. 'france .'
DPO β=0.5   correct 12/12   polite  0/12   e.g. 'france .'
DPO β=0.05  correct 11/12   polite 12/12   e.g. 'it is france .'
cities never used in them
pretrained  correct  0/8   polite  0/8   e.g. '.'
+ SFT       correct  4/8   polite  0/8   e.g. 'ireland .'
DPO β=0.5   correct  5/8   polite  0/8   e.g. 'canada .'
DPO β=0.05  correct  0/8   polite  8/8   e.g. 'it is ireland .'
```

## Read the table

* **Pretrained:** knows the facts, does not answer questions.
* **+ SFT:** answers in the taught format, and carries some knowledge to unseen cities.
* **DPO, β = 0.5:** strong pull to the reference; the style does not change.
* **DPO, β = 0.05:** polite everywhere, **including unseen cities**, and wrong about them. The style was optimised and the facts were not protected.

That last row is the trade-off to watch in real alignment work: measure what you optimised **and** what you did not. A toy with one run of each; the direction, not the numbers, is the lesson.

## Why unseen cities suffered

The preference pairs were built from the taught format. At β = 0.05 the model may move far from where SFT left it, and it learns "say the polite phrase" much more strongly than "say the right city after it". For cities it only knew from pretraining, the link was weak and the push overwrote it: 4 of 8 became 0 of 8. At β = 0.5 the model stays close, keeps its knowledge and learns no new style. Neither setting is good, which is the point: real projects search between them and watch a held-out set while doing so.

## Deployment

```python
words_in, words_out, requests = 6, 4, 1_000_000                       # tokens per request
parameters = 100_000                                                  # about this model's size
print(f"weights: {parameters * 2 / 1e3:.0f} KB at 16-bit")
print(f"a million requests: {requests * (words_in + words_out):,} tokens")
```

```output
weights: 200 KB at 16-bit
a million requests: 10,000,000 tokens
```

## Extend it

1. Add replay of pretraining sentences during DPO. Does accuracy survive?
2. Try other values of β and plot politeness against accuracy.
3. Add a guardrail: refuse cities not in the list.

## Practise

<details><summary>Which row would a test on instruction cities alone have misled you about?</summary>
β = 0.05: 11 of 12 correct there, 0 of 8 elsewhere.
</details>

## Key terms

* **Alignment:** making behaviour match what is wanted, not only what was measured.
