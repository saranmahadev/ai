This course covered networks that mostly did not win. Their **ideas** did better than the networks themselves. This lesson shows where each one can be found now.

**You need:** [[Modern Hopfield Networks and Attention]].

## The map

| Idea | Where it lives now |
| --- | --- |
| **Hopfield networks:** memory as settling into a stored pattern | the modern version is mathematically attention ([Ramsauer and others, 2020](https://arxiv.org/abs/2008.02217)) |
| **Energy functions** | energy-based and diffusion-style generative modelling |
| **Boltzmann machines** | historical step in pretraining; studied in physics and probabilistic computing |
| **Layer-wise pretraining** | replaced, but "pretrain, then fine-tune" became standard |
| **Self-organising maps** | exploring and visualising high-dimensional data |
| **Competitive learning** | codebooks that turn images and audio into tokens ([[Competitive Learning and Vector Quantization]]; [[Transformers]] shows where they go) |
| **Radial basis functions** | kernels in [[Kernel Methods]] and [[Gaussian Processes]] |
| **Reservoir computing** | forecasting small dynamical systems; hardware where a physical system is the reservoir |
| **Spiking networks** | low-power neuromorphic chips and event cameras, mainly in research and niche products |
| **Evolutionary methods** | searching designs and problems without gradients |

John Hopfield and Geoffrey Hinton received the [2024 Nobel Prize in Physics](https://www.nobelprize.org/prizes/physics/2024/summary/) "for foundational discoveries and inventions that enable machine learning with artificial neural networks".

## One idea, seen in two places

A stored-pattern memory and an attention head do the same computation: compare a query with every stored item, turn the scores into weights, and return the weighted mix.

```python
import numpy as np
memories = np.array([[1, 1, -1, -1], [1, -1, 1, -1], [-1, 1, 1, -1]], float)
noisy = np.array([1, 1, -1, 1], float)                  # memory 0 with its last entry flipped

for sharpness in (0.1, 1, 4):
    scores = sharpness * memories @ noisy
    weights = np.exp(scores) / np.exp(scores).sum()
    print(f"sharpness {sharpness:>3}: weights {weights.round(2)}  recalls {(weights @ memories).round(2)}")
```

```output
sharpness 0.1: weights [0.43 0.29 0.29]  recalls [ 0.43  0.43  0.15 -1.  ]
sharpness   1: weights [0.96 0.02 0.02]  recalls [ 0.96  0.96 -0.93 -1.  ]
sharpness   4: weights [1. 0. 0.]  recalls [ 1.  1. -1. -1.]
```

## Reading the three rows

At low sharpness the answer is a blur of all memories. At high sharpness it is the single closest one, **repaired**. Attention in a [[Self-Attention from Scratch|Transformer]] is this with learned queries, keys and values.

## Why study ideas that lost

* The same principle returns when hardware or data change, as neural networks themselves did.
* A method built for a special constraint, such as very low power, can be right even if it loses on benchmarks.
* Knowing why something failed stops you rebuilding it by accident.

## Choosing today

Start with standard methods. Reach for one of these when you have the constraint it was made for: see [[Choosing Classical vs Modern Approaches]].

## Practise

<details><summary>What plays the role of the stored memories in attention?</summary>
The keys and values of the other tokens.
</details>

<details><summary>Why might a spiking network be chosen despite lower accuracy?</summary>
On suitable hardware it can use far less power, computing only when spikes arrive.
</details>
