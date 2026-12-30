A plain encoder-decoder squeezes the whole input into one vector. **Attention** keeps every encoder state and lets the decoder choose, at each output step, which to look at.

**You need:** [[Sequence-to-Sequence Models]] and [[Softmax and Cross-Entropy in Practice]].

## Looking back instead of remembering

A translator does not memorise a whole page and then write. They write a few words and glance back at the relevant part. Attention gives the decoder that glance, and learns where to aim it.

## Three steps per output

With encoder states h₁…hₙ and decoder state s:

1. **score** each input position against s,
2. **softmax** the scores into weights,
3. take the weighted average of the h's: the **context**.

The original **additive** score (Bahdanau, Cho and Bengio, [2014](https://arxiv.org/abs/1409.0473)) is a small network, vᵀtanh(Ws + Uh). A simpler **dot product**, sᵀh, followed ([Luong and others, 2015](https://arxiv.org/abs/1508.04025)).

## One step by hand

```python
import numpy as np
H = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])      # three encoder states
s = np.array([0.0, 2.0])                                 # decoder state now
W = U = np.eye(2)
v = np.array([1.0, 1.0])

for name, scores in (("additive", np.tanh(s @ W.T + H @ U.T) @ v), ("dot", H @ s)):
    w = np.exp(scores) / np.exp(scores).sum()
    print(f"{name:9} weights {np.round(w, 2)}  context {np.round(w @ H, 2)}")
```

```output
additive  weights [0.4  0.19 0.41]  context [0.81 0.6 ]
dot       weights [0.06 0.47 0.47]  context [0.53 0.94]
```

## Train it

The reversal task that defeated the plain model:

```python no-run
import torch
from torch import nn

def run(length, steps=2000, hidden=128):
    torch.manual_seed(0)
    emb_in, emb_out = nn.Embedding(10, 32), nn.Embedding(11, 32)
    enc, dec = nn.GRU(32, hidden, batch_first=True), nn.GRUCell(32 + hidden, hidden)
    Wa, Ua, va = nn.Linear(hidden, hidden), nn.Linear(hidden, hidden, bias=False), nn.Linear(hidden, 1, bias=False)
    head = nn.Linear(2 * hidden, 10)
    params = [p for m in (emb_in, emb_out, enc, dec, Wa, Ua, va, head) for p in m.parameters()]
    optimiser = torch.optim.Adam(params, lr=0.005)

    def decode(x, teacher=None):
        H, state = enc(emb_in(x))                                    # keep every encoder state
        s, context = state[0], torch.zeros(len(x), hidden)
        token, outputs, weights = torch.full((len(x),), 10), [], []
        for t in range(x.shape[1]):
            s = dec(torch.cat([emb_out(token), context], 1), s)
            a = va(torch.tanh(Wa(s)[:, None] + Ua(H)))[:, :, 0].softmax(1)
            context = (a[:, :, None] * H).sum(1)
            logits = head(torch.cat([s, context], 1))
            outputs.append(logits); weights.append(a)
            token = teacher[:, t] if teacher is not None else logits.argmax(1)
        return torch.stack(outputs, 1), torch.stack(weights, 1)

    for _ in range(steps):
        x = torch.randint(0, 10, (64, length))
        logits, _ = decode(x, x.flip(1))
        loss = nn.functional.cross_entropy(logits.flatten(0, 1), x.flip(1).flatten())
        optimiser.zero_grad(); loss.backward()
        torch.nn.utils.clip_grad_norm_(params, 1.0); optimiser.step()
    x = torch.randint(0, 10, (1000, length))
    with torch.no_grad():
        logits, weights = decode(x)
    return (logits.argmax(-1) == x.flip(1)).all(1).float().mean().item(), weights

for length in (10, 20):
    accuracy, weights = run(length)
    print(f"length {length}: whole sequence correct {accuracy:.2f}")
print("input position looked at, per output step:", weights.mean(0).argmax(1).tolist())
```

```text
length 10: whole sequence correct 0.89
length 20: whole sequence correct 0.37
input position looked at, per output step: [19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
```

The plain model scored 0.82 and 0.07 at these lengths. Attention does better, most clearly on the longer one, although at length 20 it has not finished learning within this budget.

The model learned to read the input **backwards**: at output step t it looks near position n − t. Nobody told it where to look.

![A grid of attention weights for reversing a sequence: the bright cells form a diagonal from top right to bottom left.](_figures/alignment.svg)

## Practise

<details><summary>Do the weights depend on the output step?</summary>
Yes: each step scores the inputs afresh with its own decoder state.
</details>

## Key terms

* **Alignment:** which input positions each output step draws on.
* **Context vector:** the weighted average of encoder states.
