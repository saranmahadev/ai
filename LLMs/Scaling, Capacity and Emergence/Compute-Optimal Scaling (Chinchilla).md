Given a fixed training budget, should you train a **bigger** model, or a smaller one on **more text**? Scaling laws answer it.

**You need:** [[Causal Language Modeling as a Pretraining Objective]].

## The question behind it

Training compute is roughly 6 × parameters × tokens. With the budget fixed, doubling the model means halving the data. Small test runs that vary both let you fit a curve and choose before spending the large budget.

## Loss follows a power law

Test loss falls smoothly and predictably as models, data and compute grow ([Kaplan and others, 2020](https://arxiv.org/abs/2001.08361)). The Chinchilla study fitted

$$L(N, D) = E + \frac{A}{N^{\alpha}} + \frac{B}{D^{\beta}}, \qquad \alpha \approx 0.34,\; \beta \approx 0.28$$

with N parameters and D training tokens, and training cost about C ≈ 6ND operations.

## Reading the formula

E is the loss that no model of this kind removes, the unpredictability of text itself. The other two terms shrink as the model (N) and data (D) grow, each with diminishing returns: ten times more parameters cuts its term by a factor of about 2.2.

## Spend a budget

```python
import numpy as np
# The fit published by Hoffmann and others (2022): loss from parameters N and training tokens D
def loss(N, D):
    return 1.69 + 406.4 / N ** 0.34 + 410.7 / D ** 0.28

budget = 6 * 70e9 * 1.4e12                       # the compute used for Chinchilla
for N in (4e9, 16e9, 70e9, 280e9):
    D = budget / (6 * N)
    print(f"{N / 1e9:4.0f}B parameters on {D / 1e12:6.2f}T tokens: loss {loss(N, D):.3f}")

sizes = np.geomspace(1e9, 1e12, 2000)
best = sizes[np.argmin(loss(sizes, budget / (6 * sizes)))]
print(f"best: about {best / 1e9:.0f}B parameters, {budget / (6 * best) / best:.0f} tokens per parameter")
```

```output
   4B parameters on  24.50T tokens: loss 1.984
  16B parameters on   6.12T tokens: loss 1.936
  70B parameters on   1.40T tokens: loss 1.937
 280B parameters on   0.35T tokens: loss 1.983
best: about 32B parameters, 93 tokens per parameter
```

Both too big (starved of data) and too small (no capacity) lose.

## A discrepancy worth noticing

The paper's headline rule is about **20 tokens per parameter**, and its conclusion that earlier very large models were under-trained on data ([Hoffmann and others, 2022](https://arxiv.org/abs/2203.15556)). Yet the printed formula puts the optimum far higher. A [replication (Besiroglu and others, 2024)](https://arxiv.org/abs/2404.10102) found that this particular fit is inconsistent with the paper's other two methods, and that refitting it brings the three into agreement. Run the formula yourself before quoting it.

```bench
id: chinchilla-optimal
title: Divide the budget
fallback: Change the compute budget and find the model size with the lowest loss.
```

## Reading the sweep

The best choice is in the middle, and the curve is flat there: 16 and 70 billion parameters differ by 0.001. A flat optimum gives room to choose for other reasons, such as the cost of serving the model.

## Cautions

The constants depend on the data, tokenizer and architecture; do not treat the numbers as laws of nature. And "optimal" counts **training** cost only.

## Practise

<details><summary>Why do many models train far beyond 20 tokens per parameter?</summary>
A smaller model is cheaper to run; if it will serve many requests, extra training pays for itself.
</details>

## Key terms

* **Scaling law:** a fitted relation between resources and loss.
