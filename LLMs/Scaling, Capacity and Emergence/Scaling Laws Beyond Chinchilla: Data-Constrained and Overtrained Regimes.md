Two cases break the simple recipe: you plan to **serve** the model heavily, or you **run out of data**.

**You need:** [[Compute-Optimal Scaling (Chinchilla)]].

## Why ignore the optimum

The compute-optimal point minimises loss for a given **training** cost. A popular model may answer billions of requests, and then the cost of each forward pass matters more than the cost of training it once.

## Overtraining on purpose

Reach the same loss with a smaller model and more data:

```python
import numpy as np
# The fit published by Hoffmann and others (2022): loss from parameters N and training tokens D
def loss(N, D):
    return 1.69 + 406.4 / N ** 0.34 + 410.7 / D ** 0.28

target = loss(70e9, 1.4e12)
for N in (70e9, 30e9, 13e9):
    needed = (410.7 / (target - 1.69 - 406.4 / N ** 0.34)) ** (1 / 0.28) if target > 1.69 + 406.4 / N ** 0.34 else None
    if needed:
        print(f"{N / 1e9:3.0f}B: needs {needed / 1e12:5.1f}T tokens, {6 * N * needed / (6 * 70e9 * 1.4e12):4.1f}× the training compute, "
              f"{N / 70e9:.0%} of the cost per request")
    else:
        print(f"{N / 1e9:3.0f}B: cannot reach that loss with any amount of data")
```

```output
 70B: needs   1.4T tokens,  1.0× the training compute, 100% of the cost per request
 30B: needs   2.7T tokens,  0.8× the training compute, 43% of the cost per request
 13B: needs   8.4T tokens,  1.1× the training compute, 19% of the cost per request
```

A smaller model needs far more data, and then serves every request at a fraction of the cost. Under this particular fit the training compute barely changes; under a fit with a 20-tokens-per-parameter optimum, shrinking the model this way costs noticeably **more** to train (see the caution in the previous lesson). Far enough down, no amount of data reaches the target. LLaMA chose smaller models trained on more data for this reason.

## Reading the three models

All reach the same predicted loss. The 13B model uses six times the data of the 70B one and serves each request at under a fifth of the cost. To decide, add training cost to the cost of all the requests you expect: with little traffic the larger model wins, with much traffic the smaller.

## Running out of data

High-quality text is finite. Repeating it has diminishing value: [Muennighoff and others (2023)](https://arxiv.org/abs/2305.16264) found up to about four passes nearly as useful as new text, and little gain much beyond.

The responses: better filtering, synthetic data ([[Synthetic Data for Pretraining]]), other languages and media, and spending compute after pretraining ([[Test-Time Compute Scaling]]).

## Practise

<details><summary>When is the smaller, overtrained model the wrong choice?</summary>
When it will be used rarely, so the extra training never pays back, or when the capability needs a larger model.
</details>

## Key terms

* **Data-constrained:** limited by available text more than by compute.
