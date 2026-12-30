To give a large model a new style or voice, train **a few new numbers** and leave the rest frozen.

**You need:** [[Voice Cloning and Speaker Adaptation]].

## Why a small correction can be enough

A new style is usually a narrow change to what the model already does, so it can be expressed with a matrix of low rank, far fewer numbers than the weight itself.

## LoRA: a small correction

Add to a frozen matrix W the product of two thin ones:

$$W' = W + B A, \qquad B \in \mathbb{R}^{d \times r},\; A \in \mathbb{R}^{r \times d}$$

```python
import numpy as np
rng = np.random.default_rng(0)
d = 64
W = rng.normal(size=(d, d))
change = rng.normal(size=(d, 4)) @ rng.normal(size=(4, d)) / 4        # the needed change happens to be small-rank
x = rng.normal(size=(500, d))
target = x @ (W + change)

for r in (1, 4, 8):
    B, A = np.zeros((d, r)), rng.normal(0, 0.1, (r, d))
    for _ in range(1500):
        error = x @ (W + B @ A) - target
        gB, gA = x.T @ error @ A.T / 500, B.T @ x.T @ error / 500
        B -= 0.02 * gB
        A -= 0.02 * gA
    left = np.abs(x @ (W + B @ A) - target).mean() / np.abs(x @ change).mean()
    print(f"rank {r}: {2 * d * r:4} trained numbers of {d * d}, {left:.0%} of the gap remains")
```

```output
rank 1:  128 trained numbers of 4096, 72% of the gap remains
rank 4:  512 trained numbers of 4096, 0% of the gap remains
rank 8: 1024 trained numbers of 4096, 0% of the gap remains
```

At the rank of the needed change, the gap closes. B starts at zero, so training begins from the original model.

## Reading the ranks

The change needed in this example has a rank between 1 and 4. At rank 1, 72% of the gap remains; at rank 4 it closes with an eighth of the numbers; rank 8 buys nothing more. With real models the right rank is not known in advance: start small and raise it while held-out results improve.

## In practice

A few megabytes per style, swappable and combinable. It suits adding a style or a domain; it is weaker at adding much new knowledge. Source: [Hu and others, 2021](https://arxiv.org/abs/2106.09685). See [[Transfer Learning and Fine-Tuning]] and [[Mixed Precision Training]] for cheaper training.

## Practise

<details><summary>Why keep the base model frozen?</summary>
To save memory and to keep its general abilities.
</details>

## Key terms

* **Adapter:** a small trainable addition to a frozen model.
