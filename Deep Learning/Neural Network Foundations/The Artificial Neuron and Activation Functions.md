An **artificial neuron** takes a weighted sum, adds a bias and applies an **activation function**: a = f(w·x + b). The choice of f decides how well a deep network trains.

**You need:** [[From Linear Models to Neural Networks]] and [[Dot Product]].

## The two parts of a neuron

The weighted sum measures how strongly the input matches a pattern set by the weights; the bias moves the point at which it starts to respond. The activation then bends the result, and without that bend layers would add nothing.

## The common choices

![Plots of the sigmoid, tanh and ReLU functions.](_figures/activations.svg)

| Function | Formula | Largest slope | Used for |
| --- | --- | --- | --- |
| sigmoid | 1/(1+e⁻ᶻ) | 0.25 | a probability output |
| tanh | (eᶻ−e⁻ᶻ)/(eᶻ+e⁻ᶻ) | 1 | some recurrent nets |
| ReLU | max(0, z) | 1 | default hidden layers |
| Leaky ReLU | max(0.01z, z) | 1 | avoiding dead units |
| GELU | z·Φ(z) | about 1.1 | Transformers |

```python
import numpy as np
z = np.array([-10.0, -1, 0, 1, 10])
sig = 1 / (1 + np.exp(-z))
print("sigmoid      ", np.round(sig, 4))
print("sigmoid slope", np.round(sig * (1 - sig), 4))
print("ReLU slope   ", (z > 0).astype(int))
```

```output
sigmoid       [0.     0.2689 0.5    0.7311 1.    ]
sigmoid slope [0.     0.1966 0.25   0.1966 0.    ]
ReLU slope    [0 0 0 1 1]
```

A sigmoid **saturates**: far from zero its slope is nearly nothing, so little gradient gets through.

## Why that matters in depth

Gradients are multiplied by a slope at every layer.

```python
for layers in (1, 5, 20):
    print(layers, f"sigmoid at best {0.25 ** layers:.1e}", " active ReLU", 1.0 ** layers)
```

```output
1 sigmoid at best 2.5e-01  active ReLU 1.0
5 sigmoid at best 9.8e-04  active ReLU 1.0
20 sigmoid at best 9.1e-13  active ReLU 1.0
```

ReLU passes the gradient unchanged where it is active. Its own risk is a **dead** unit: if its input is always negative, its gradient is zero and it never recovers.

```bench
id: activation-zoo
title: Shapes and slopes
fallback: Move the input and compare each activation function and its slope.
```

## Reading the slopes

The sigmoid's slope is at most 0.25, reached only at zero, and about 0 at the ends. Multiply 0.25 by itself 20 times and a gradient of 1 arrives as 9.1e-13, too small to change anything. This is the arithmetic that made deep sigmoid networks hard to train.

## Output layers

No activation for a number; sigmoid for a yes/no probability; softmax for one of many classes.

## Practise

<details><summary>Why is a step function unusable for gradient training?</summary>
Its slope is zero everywhere except at the jump, where it is undefined.
</details>

## Key terms

* **Saturation:** a region where the output barely changes.
* **Dead ReLU:** a unit stuck at zero.
