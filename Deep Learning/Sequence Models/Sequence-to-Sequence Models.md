To turn one sequence into another of a different length, an **encoder** reads the input into a state, and a **decoder** generates the output from it.

**You need:** [[Bidirectional and Stacked RNNs]] and [[Recurrent Neural Networks]].

![The encoder passes one fixed-size vector to the decoder, which produces the output one step at a time.](_figures/seq2seq.svg)

## Two networks, one handover

The encoder's only output is its final state. Everything the decoder will ever know about the input must be in that one vector.

## Training and use

In training the decoder is given the correct previous symbol (**teacher forcing**). In use it must feed back its own guesses, so one early mistake can derail the rest. Choosing outputs is a subject of its own, taken up in [[Generative AI]].

## Predict before reading

The task is to write the input digits backwards. A person can do it with any length by looking again. What happens to a model that cannot look again, as the input grows from 5 to 40 digits?

## See the bottleneck

Task: read digits and write them in reverse.

```python no-run
import torch
from torch import nn

def run(length, steps=1500, hidden=128):
    torch.manual_seed(0)
    emb_in, emb_out = nn.Embedding(10, 32), nn.Embedding(11, 32)      # 10 is the start symbol
    enc, dec = nn.GRU(32, hidden, batch_first=True), nn.GRU(32, hidden, batch_first=True)
    head = nn.Linear(hidden, 10)
    params = [p for m in (emb_in, emb_out, enc, dec, head) for p in m.parameters()]
    optimiser = torch.optim.Adam(params, lr=0.005)
    for _ in range(steps):
        x = torch.randint(0, 10, (64, length))
        y = x.flip(1)
        _, state = enc(emb_in(x))                                     # the whole input, as one vector
        shifted = torch.cat([torch.full((64, 1), 10), y[:, :-1]], 1)
        out, _ = dec(emb_out(shifted), state)
        loss = nn.functional.cross_entropy(head(out).flatten(0, 1), y.flatten())
        optimiser.zero_grad(); loss.backward()
        torch.nn.utils.clip_grad_norm_(params, 1.0); optimiser.step()
    x = torch.randint(0, 10, (1000, length))
    with torch.no_grad():
        _, state = enc(emb_in(x))
        token, outputs = torch.full((1000, 1), 10), []
        for _ in range(length):
            out, state = dec(emb_out(token), state)
            token = head(out).argmax(-1)
            outputs.append(token)
    return (torch.cat(outputs, 1) == x.flip(1)).all(1).float().mean().item()

for length in (5, 10, 20, 40):
    print(f"length {length:2}: whole sequence correct {run(length):.2f}")
```

```text
length  5: whole sequence correct 0.96
length 10: whole sequence correct 0.82
length 20: whole sequence correct 0.07
length 40: whole sequence correct 0.00
```

The vector between them has a fixed size, so longer inputs lose detail. The fix is to let the decoder look back at every encoder state: [[Encoder-Decoder Architectures with Attention]].

Source: Sutskever, Vinyals and Le, [Sequence to Sequence Learning](https://arxiv.org/abs/1409.3215) (2014).

## Practise

<details><summary>Why is teacher forcing not available at test time?</summary>
The correct output is what we are trying to produce.
</details>

## Key terms

* **Encoder-decoder:** one network reads, another writes.
