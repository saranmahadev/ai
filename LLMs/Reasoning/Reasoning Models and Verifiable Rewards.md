A **reasoning model** is trained to produce long working before answering. The key ingredient is a task where a program can **check** the answer, and reinforcement learning on that check.

**You need:** [[Chain-of-Thought Prompting]] and [[Reinforcement Learning from Human Feedback (RLHF)]].

![Sample many attempts, check the answers with a program, train on what passes, repeat.](_figures/loop.svg)

## Verifiable rewards

| Task | The check |
| --- | --- |
| maths | does the final answer match? |
| code | do the tests pass? |
| puzzles | does the solution satisfy the rules? |
| formatting | does it parse? |

No reward model is learned, so there is less to fool and labels are nearly free.

## Why a checker changes things

Imitating worked solutions can at best copy their authors. Trying, checking and keeping what worked can find working that nobody wrote down, and a program can give that signal millions of times without anyone labelling anything.

## Run the loop

A tiny model first imitates working that slips in 15% of steps. Then it is trained only on its own attempts whose **final answer** is correct:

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

def problems(n):
    digits = torch.randint(0, 10, (n, K))
    return torch.cat([digits, torch.full((n, 1), BOS)], 1)

def sloppy(n, error=0.15):
    """Worked solutions written by someone who slips in 15% of steps."""
    q = problems(n)
    total, steps = torch.zeros(n, dtype=torch.long), []
    for i in range(K):
        slip = (torch.rand(n) < error) * (torch.randint(0, 2, (n,)) * 2 - 1)
        total = (total + q[:, i] + slip) % 10
        steps.append(total)
    return torch.cat([q, torch.stack(steps, 1)], 1)

def fit(model, opt, x):
    loss = F.cross_entropy(model(x[:, :-1])[:, K:].flatten(0, 1), x[:, K + 1:].flatten())
    opt.zero_grad(); loss.backward(); opt.step()

@torch.no_grad()
def attempt(model, q, temperature=1.0):
    seq = q
    for _ in range(K):
        p = (model(seq)[:, -1, :10] / temperature).softmax(-1)
        seq = torch.cat([seq, torch.multinomial(p, 1)], 1)
    return seq

def measure(model):
    x = attempt(model, problems(4000))
    truth = x[:, :K].cumsum(1) % 10
    right = x[:, -1] == truth[:, -1]                        # all a checker can see
    clean = (x[:, K + 1:] == truth).all(1)                  # every step correct
    return right.float().mean().item(), (right & clean).sum().item() / right.sum().item()

torch.manual_seed(0)
model = Tiny()
opt = torch.optim.AdamW(model.parameters(), lr=2e-3)
for _ in range(1500):
    fit(model, opt, sloppy(128))

opt = torch.optim.AdamW(model.parameters(), lr=5e-4)
print("round   sampled answers correct   of those, every step correct")
for round_ in range(5):
    acc, clean = measure(model)
    print(f"{round_:5}   {acc:22.0%}   {clean:27.0%}")
    if round_ == 4:
        break
    for _ in range(100):
        x = attempt(model, problems(512))
        good = x[x[:, -1] == (x[:, :K].sum(1) % 10)]        # the verifier checks only the answer
        fit(model, opt, good)
```

```text
round   sampled answers correct   of those, every step correct
    0                      40%                           68%
    1                      98%                          100%
    2                     100%                          100%
    3                     100%                          100%
    4                     100%                          100%
```

One round removes most of the slips. No one showed it correct working; the checker's yes or no was enough. This simplest form, sample and fine-tune on successes, is essentially [STaR](https://arxiv.org/abs/2203.14465).

Look at the first row: a good share of accepted attempts had wrong steps that cancelled out ([[Process Reward vs. Outcome Reward]]).

## How current models do it

* OpenAI's o1 (2024) popularised models that reason at length before replying.
* [DeepSeek-R1](https://arxiv.org/abs/2501.12948) (2025) published a recipe: reinforcement learning with rule-based rewards for correct answers and format, using **GRPO**, which compares several attempts at the same question with each other instead of training a value model ([DeepSeekMath](https://arxiv.org/abs/2402.03300)). Longer reasoning, including re-checking, emerged during training.

The GRPO score of attempt i among its group:

$$A_i = \frac{r_i - \text{mean}(r)}{\text{std}(r)}$$

```python
import numpy as np
rewards = np.array([1, 0, 0, 1, 0, 0, 0, 0])          # 8 attempts at one question
advantage = (rewards - rewards.mean()) / rewards.std()
print(advantage.round(2))
```

```output
[ 1.73 -0.58 -0.58  1.73 -0.58 -0.58 -0.58 -0.58]
```

A rare success gets a large push. If all 8 succeed or all fail, there is nothing to learn from that question.

## Reading the GRPO scores

Two of eight attempts succeeded. Each scores (1 − 0.25) / 0.433 = 1.73, and each failure −0.58: the successes are pushed up hard and the failures mildly down. The comparison is within one question, so a hard question that the model rarely solves gives its rare success a large weight, and an easy one that it always solves gives no signal at all. Choosing training problems of suitable difficulty therefore matters.

## Limits

* Works best where checking is cheap and exact; essays and advice have no such checker.
* Models can game the check, for instance by special-casing tests ([[Reward Hacking and Sycophancy]]).
* The visible reasoning is not a reliable record of why the model answered ([Chen and others, 2025](https://arxiv.org/abs/2505.05410)).

## Practise

<details><summary>Why must the starting model sometimes succeed?</summary>
With no successful attempts there is nothing to reinforce.
</details>

## Key terms

* **Verifiable reward:** a score computed by a program that checks the result.
