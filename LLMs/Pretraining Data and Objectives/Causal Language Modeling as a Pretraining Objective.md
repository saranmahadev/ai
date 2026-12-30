Pretraining has one objective: at every position, predict the **next** token from the earlier ones.

**You need:** [[Pretraining Corpora and Data Curation]] and [[Softmax and Cross-Entropy in Practice]].

$$\mathcal{L} = -\frac1T \sum_{t=1}^{T} \log p_\theta(x_{t+1} \mid x_1, \dots, x_t)$$

## Why this objective

The loss is the surprise at the true next token: −ln p. Predicting it with certainty costs 0, and giving it 2% costs 3.91. To drive the average down, the model has to use whatever helps predict: spelling, grammar, facts, the flow of an argument. The single objective needs no examples of those skills.

## The loss on one sentence

```python
import numpy as np
tokens = ["the", "cat", "sat", "down"]
# the model's probability for the CORRECT next token at each position (illustrative)
p = {"the → cat": 0.02, "the cat → sat": 0.30, "the cat sat → down": 0.55}
for context, prob in p.items():
    print(f"{context:20} p = {prob:.2f}   loss {-np.log(prob):.2f}")
loss = -np.mean(np.log(list(p.values())))
print(f"average loss {loss:.2f}, perplexity {np.exp(loss):.1f}")
```

```output
the → cat            p = 0.02   loss 3.91
the cat → sat        p = 0.30   loss 1.20
the cat sat → down   p = 0.55   loss 0.60
average loss 1.90, perplexity 6.7
```

Surprising words cost more. An untrained model with vocabulary V starts near ln V:

```python
print(f"ln(50,000) = {np.log(50000):.1f}")
```

```output
ln(50,000) = 10.8
```

```bench
id: clm-loss-teacher-forcing
title: Predict each next token
fallback: Step along a sentence and see the loss at each position.
```

## Reading the numbers

The average loss 1.90 becomes a **perplexity** of e^1.90 ≈ 6.7: the model is as uncertain as if it were choosing evenly among about 7 tokens. A model that knows nothing about a 50,000-token vocabulary scores ln 50,000 ≈ 10.8, a useful first check that training has started correctly.

## Teacher forcing

During training the model is given the **true** previous tokens, even where it would have predicted something else. So all positions can be computed at once, in parallel. When generating, it must feed on its own output, where an early mistake carries forward.

## Every training pair comes from shifting

![A sentence of words, with each input position paired with the word that follows it as the target.](_figures/shifted-targets.svg)

## A whole training run, small enough to read

This model knows only the previous word, but it is trained exactly as large models are: predict, compare with what came next, adjust.

```python
text = "the cat sat . the dog sat . the cat ran . ".split()
vocab = sorted(set(text))
ids = np.array([vocab.index(w) for w in text])
inputs, targets = ids[:-1], ids[1:]                  # the target is the next word

logits = np.zeros((len(vocab), len(vocab)))          # one row of scores per previous word
for step in range(501):
    z = logits[inputs]
    probs = np.exp(z) / np.exp(z).sum(axis=1, keepdims=True)
    loss = -np.mean(np.log(probs[np.arange(len(targets)), targets]))
    if step in (0, 1, 10, 500):
        print(f"step {step:3}: loss {loss:.3f}")
    grad = probs.copy()
    grad[np.arange(len(targets)), targets] -= 1      # predicted minus what actually came next
    np.add.at(logits, inputs, -0.5 * grad)

row = np.exp(logits[vocab.index("cat")])
row = row / row.sum()
print("after 'cat':", {w: round(float(p), 2) for w, p in zip(vocab, row) if p > 0.01})
```

```output
step   0: loss 1.792
step   1: loss 1.256
step  10: loss 0.433
step 500: loss 0.302
after 'cat': {'ran': 0.5, 'sat': 0.5}
```

At step 0 every word is equally likely, so the loss is ln 6 ≈ 1.79. Training pushes up the score of whatever actually followed. After "cat" the model ends up giving "sat" and "ran" about half each, because the text contains each once. No amount of training can do better: the previous word alone does not decide which comes next. A model that reads more context can, and that is the whole case for long contexts.

## The off-by-one that looks like success

```python
def final_loss(inputs, targets, steps=500):
    logits = np.zeros((len(vocab), len(vocab)))
    for _ in range(steps):
        z = logits[inputs]
        probs = np.exp(z) / np.exp(z).sum(axis=1, keepdims=True)
        grad = probs.copy()
        grad[np.arange(len(targets)), targets] -= 1
        np.add.at(logits, inputs, -0.5 * grad)
    return -np.mean(np.log(probs[np.arange(len(targets)), targets]))

print(f"targets shifted by one:  {final_loss(ids[:-1], ids[1:]):.3f}")
print(f"targets not shifted:     {final_loss(ids[:-1], ids[:-1]):.3f}")
```

```output
targets shifted by one:  0.302
targets not shifted:     0.002
```

With targets not shifted, the model only has to copy its input, and the loss falls towards zero. A loss far better than anyone else's is a reason to check the data, not to celebrate.

## No labels needed

The text supplies the answers, which is why training can use trillions of tokens. This is **self-supervised** learning.

## Practise

<details><summary>Why does a falling loss not guarantee a helpful assistant?</summary>
It measures predicting text, including unhelpful text, not doing what a user wants.
</details>

## Key terms

* **Teacher forcing:** training with the true history as input.
