Before the first training step, the random starting weights already decide whether signals can get through a deep network. **Initialisation** chooses their spread so that signals neither blow up nor die out.

**You need:** [[The Multilayer Feedforward Network]] and [[Variance and Standard Deviation]].

## A chain of amplifiers

Each layer multiplies the signal's variance by about n·s². A factor of 2 over 20 layers is a million; a factor of one half is a millionth. Only a factor near 1 keeps numbers usable.

## Why scale matters

A unit adds n weighted inputs. If weights have variance s², the sum's variance is about n·s² times the inputs'. That factor is applied again at every layer.

```python
import numpy as np
rng = np.random.default_rng(0)

def sizes(scale, f, layers=20, n=256):
    h = rng.normal(size=(500, n))
    out = []
    for _ in range(layers):
        h = f(h @ (rng.normal(size=(n, n)) * scale(n)))
        out.append(h.std())
    return out

linear, relu = lambda z: z, lambda z: np.maximum(z, 0)
for label, scale, f in (
        ("linear, s = 1",        lambda n: 1.0,               linear),
        ("linear, s = 1/√n",     lambda n: 1 / np.sqrt(n),    linear),
        ("linear, s = 0.1/√n",   lambda n: 0.1 / np.sqrt(n),  linear),
        ("ReLU,   s = 1/√n",     lambda n: 1 / np.sqrt(n),    relu),
        ("ReLU,   s = √(2/n)",   lambda n: np.sqrt(2 / n),    relu)):
    o = sizes(scale, f)
    print(f"{label:20} layer 1: {o[0]:8.2e}   layer 10: {o[9]:8.2e}   layer 20: {o[19]:8.2e}")
```

```output
linear, s = 1        layer 1: 1.60e+01   layer 10: 1.11e+12   layer 20: 1.20e+24
linear, s = 1/√n     layer 1: 9.99e-01   layer 10: 1.01e+00   layer 20: 1.03e+00
linear, s = 0.1/√n   layer 1: 1.00e-01   layer 10: 1.01e-10   layer 20: 1.01e-20
ReLU,   s = 1/√n     layer 1: 5.88e-01   layer 10: 2.69e-02   layer 20: 6.83e-04
ReLU,   s = √(2/n)   layer 1: 8.25e-01   layer 10: 9.04e-01   layer 20: 8.08e-01
```

## The two standard rules

| Name | Variance | For |
| --- | --- | --- |
| Xavier / Glorot ([2010](https://proceedings.mlr.press/v9/glorot10a.html)) | 2 / (inputs + outputs) | tanh, sigmoid |
| He / Kaiming ([2015](https://arxiv.org/abs/1502.01852)) | 2 / inputs | ReLU family |

ReLU zeroes about half the signal, so He doubles the variance to make up for it.

```bench
id: weight-init-depth
title: Signal scale across ten random layers
fallback: Change the initialisation scale and watch the signal explode, hold or vanish layer by layer.
```

## Reading the five rows

With s = 1 the activations reach 1.2e+24 by layer 20; with s = 0.1/√n they shrink to 1e-20. Only 1/√n holds steady for a linear network. Put ReLU in and that same choice fades to 6.83e-04, while √(2/n) stays near 1. The right scale depends on the activation.

## The rest

Biases usually start at zero. Weights must be **random**: identical units would receive identical gradients for ever. Normalisation layers and residual connections make networks much less sensitive to the choice, and frameworks have sensible defaults, but a very deep network built from scratch still needs care.

## Practise

<details><summary>He initialisation for a layer with 200 inputs: what standard deviation?</summary>
√(2/200) = 0.1.
</details>

## Key terms

* **Fan-in:** number of inputs to a unit.
