Now train a recurrent network to predict the next character, then let it write.

**You need:** [[Long Short-Term Memory]], [[Backpropagation Through Time]] and [[Language Models from N-grams to Networks]].

## The training signal

At every character the network predicts the next one and is told the truth. A long text gives millions of such lessons with no labelling.

## Model and training

```python
import numpy as np
text = ("the cat sat on the mat. the dog sat on the log. "
        "a cat ran to the dog. a dog ran to the cat. the cat saw a log. ") * 20
chars = sorted(set(text))
ix = {c: i for i, c in enumerate(chars)}
data = np.array([ix[c] for c in text])
V, H, T = len(chars), 64, 25
rng = np.random.default_rng(0)
P = {"Wxh": rng.normal(0, 0.1, (H, V)), "Whh": np.eye(H) * 0.9, "Why": rng.normal(0, 0.1, (V, H)),
     "b": np.zeros(H), "c": np.zeros(V)}
memory = {k: np.zeros_like(v) for k, v in P.items()}

def softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()

pos, h, losses = 0, np.zeros(H), []
for step in range(3000):
    if pos + T + 1 >= len(data):
        pos, h = 0, np.zeros(H)
    xs, ys = data[pos:pos + T], data[pos + 1:pos + T + 1]
    hs, ps = [h], []
    for x, y in zip(xs, ys):                                    # forward
        hs.append(np.tanh(P["Wxh"][:, x] + P["Whh"] @ hs[-1] + P["b"]))
        ps.append(softmax(P["Why"] @ hs[-1] + P["c"]))
    losses.append(-np.mean([np.log(p[y]) for p, y in zip(ps, ys)]))
    G = {k: np.zeros_like(v) for k, v in P.items()}
    dh_next = np.zeros(H)
    for t in range(T - 1, -1, -1):                              # backward through time
        dy = ps[t].copy(); dy[ys[t]] -= 1
        G["Why"] += np.outer(dy, hs[t + 1]); G["c"] += dy
        dz = (P["Why"].T @ dy + dh_next) * (1 - hs[t + 1] ** 2)
        G["Wxh"][:, xs[t]] += dz; G["Whh"] += np.outer(dz, hs[t]); G["b"] += dz
        dh_next = P["Whh"].T @ dz
    for k in P:                                                 # clip, then Adagrad
        g = np.clip(G[k], -5, 5)
        memory[k] += g * g
        P[k] -= 0.1 * g / np.sqrt(memory[k] + 1e-8)
    h, pos = hs[-1], pos + T

print(f"perplexity: first 100 steps {np.exp(np.mean(losses[:100])):.2f}, last 100 steps {np.exp(np.mean(losses[-100:])):.2f}")
```

```output
perplexity: first 100 steps 16.70, last 100 steps 1.01
```

## What temperature does here

The network outputs a score for each character. Dividing the scores by the temperature before turning them into probabilities sharpens them below 1 and flattens them above it, so high values pick unlikely characters and words come apart.

## Let it write

```python
def sample(length, temperature, seed=1):
    r, h, x, out = np.random.default_rng(seed), np.zeros(H), ix["."], []
    for _ in range(length):
        h = np.tanh(P["Wxh"][:, x] + P["Whh"] @ h + P["b"])
        x = r.choice(V, p=softmax((P["Why"] @ h + P["c"]) / temperature))
        out.append(chars[x])
    return "".join(out)

for t in (0.3, 1.0, 2.0):
    print(f"temperature {t}: {sample(70, t)!r}")
```

```output
temperature 0.3: ' the cat. the cat saw a log. the cat sat on the mat. the dog sat on th'
temperature 1.0: ' the cat. the cat saw a log. the cat sat on the mat. the dog ran to th'
temperature 2.0: ' the cat. the cat saw atotddht. a dog ran toe dog. a dogathe  olt. thm'
```

A perplexity near 1 means the network has **memorised** this tiny, repetitive text, so temperatures up to 1 write its sentences back almost perfectly; only a high temperature shakes it loose, into garble. With a large, varied corpus it cannot memorise and must learn general patterns. The same loop (predict, sample, feed back) drives large language models.

## Read more

Andrej Karpathy, [The Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) (2015).

## Practise

<details><summary>Why keep the hidden state between windows?</summary>
So the model remembers what came before the window, even though gradients stop at its edge.
</details>

## Key terms

* **Sampling:** drawing the next symbol from the predicted distribution.
