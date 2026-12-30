Pretraining has one objective: at every position, predict the **next** token from the earlier ones.

**You need:** [[Pretraining Corpora and Data Curation]] and [[Softmax and Cross-Entropy in Practice]].

$$\mathcal{L} = -\frac1T \sum_{t=1}^{T} \log p_\theta(x_{t+1} \mid x_1, \dots, x_t)$$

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

## Teacher forcing

During training the model is given the **true** previous tokens, even where it would have predicted something else. So all positions can be computed at once, in parallel. When generating, it must feed on its own output, where an early mistake carries forward.

## No labels needed

The text supplies the answers, which is why training can use trillions of tokens. This is **self-supervised** learning.

## Practise

<details><summary>Why does a falling loss not guarantee a helpful assistant?</summary>
It measures predicting text, including unhelpful text, not doing what a user wants.
</details>

## Key terms

* **Teacher forcing:** training with the true history as input.
