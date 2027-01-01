Look at where a trained language model directs its attention, and you find something odd. Head after head stares at the very **first** token, even when that token is a meaningless marker. This is not a fault. It is how a head says "nothing for me here", and if you delete that first token, the model falls apart.

**You need:** [[KV-Caching for Autoregressive Inference]] and [[Sparse and Local (Windowed) Attention]].

## Attention cannot abstain

The softmax makes the weights add up to 1. So a head **must** hand out all of its attention, at every word, whether or not anything relevant is there.

Suppose a head looks for the verb belonging to a subject, and the current word is not a subject. It would like to do nothing. The best it can do is to look at something harmless. Training finds such a place: a token whose **value** vector is close to zero, so that gathering from it adds almost nothing.

Why the first token? It is the only one that every later position can see.

## Take it away

Here is one head with hand-made numbers. Token 0 attracts attention strongly and carries almost nothing. None of the others is relevant.

```python
import numpy as np
softmax = lambda s: np.exp(s - s.max()) / np.exp(s - s.max()).sum()
rng = np.random.default_rng(1)

scores = np.array([5.0, 0.3, -0.2, 0.1, 0.4, 0.0, 0.2])            # token 0 is the resting place
values = rng.normal(0, 1, (7, 16)); values[0] *= 0.01
relevant = scores.copy(); relevant[3] = 8.0                         # the same head when token 3 is what it wants

def output(s, keep):
    w = softmax(s[keep])
    return w, np.linalg.norm(w @ values[keep])

everything, recent = np.arange(7), np.arange(3, 7)
for name, s in (("nothing relevant", scores), ("token 3 relevant", relevant)):
    for label, keep in (("all tokens", everything), ("last 4 only", recent), ("first + last 4", np.r_[0, recent])):
        w, size = output(s, keep)
        print(f"{name}, {label:15} weights {np.round(w, 2).tolist()}  size of output {size:.2f}")
```

```output
nothing relevant, all tokens      weights [0.96, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01]  size of output 0.06
nothing relevant, last 4 only     weights [0.23, 0.31, 0.21, 0.25]  size of output 1.51
nothing relevant, first + last 4  weights [0.97, 0.01, 0.01, 0.01, 0.01]  size of output 0.05
token 3 relevant, all tokens      weights [0.05, 0.0, 0.0, 0.95, 0.0, 0.0, 0.0]  size of output 2.91
token 3 relevant, last 4 only     weights [1.0, 0.0, 0.0, 0.0]  size of output 3.06
token 3 relevant, first + last 4  weights [0.05, 0.95, 0.0, 0.0, 0.0]  size of output 2.92
```

## Reading the output

With all tokens, 96% of the attention rests on token 0, and the head adds almost nothing: 0.06. Drop the first token, and the same attention has to land somewhere. It spreads over four irrelevant words, and the head, which wanted to stay silent, now shouts.

Keep the first token together with the recent ones, and the head is quiet again. And when something relevant does turn up, all three agree: the resting place does not get in the way.

Multiply this by hundreds of heads, and you see why a model fails as soon as its first tokens leave the memory.

## Why it matters: endless conversations

The cache of a running conversation grows without limit. The obvious cure is to keep only the last few thousand tokens. Xiao and others ([2023](https://arxiv.org/abs/2309.17453)) showed that this breaks the model at the moment the first token drops out.

Their remedy is almost comically small: **always keep the first four tokens**, along with the recent window. With that, models that had collapsed kept running smoothly over millions of tokens.

Be clear about what it gives you. The model keeps writing sensibly. It does **not** remember the part that was dropped.

## Where else it shows up

* **Reading attention maps.** A bright first column means "no opinion". Leave it out before you interpret the rest.
* **Rounding numbers.** The first token's inner values can be enormous, which upsets methods that store every value with the same scale ([[Quantization]]).
* **Prompts.** If a model was trained with a start marker, leaving it out removes the usual resting place, and quality drops for no visible reason.

## Can it be designed away?

Sinks appear during training, with time, in models large and small. When Gu and others ([2024](https://arxiv.org/abs/2410.10781)) replaced the softmax by a function that does not force the weights to add up to 1, sinks did not form in models of up to a billion parameters. That supports the explanation above. Some newer designs give each head a **gate**, so that it can really say nothing.

## Practise

<details><summary>Why does the value vector of a sink have to be small?</summary>
The head's output is the weighted sum of values. With nearly all the weight on the sink, a large value there would be added at every word.
</details>

<details><summary>You keep the first four tokens and the last 4,000 of a long chat. The user asks about something said 20,000 tokens ago. What happens?</summary>
The model cannot see it, and may make something up. The trick keeps it stable, and does not give it a memory. For that, store and look up old messages.
</details>

## Key terms

* **Attention sink:** a token, usually the first, that receives much attention without carrying useful information.
* **Streaming generation:** generating without end while keeping only part of the past in memory.
