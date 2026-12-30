The gradient reaching an early layer is a **product** of one factor per later layer. Products of small numbers vanish; products of large ones explode.

**You need:** [[Backpropagation in General]] and [[Weight Initialization]].

## Where the product comes from

The backward recursion multiplies by the weights and by the activation's slope at every layer:

$$\delta^{(l-1)} = \big(\delta^{(l)}W^{(l)\top}\big)\odot f'(z^{(l-1)})$$

A sigmoid's slope is at most 0.25, so ten layers shrink by up to 0.25¹⁰ ≈ 10⁻⁶ before the weights are counted.

## Why early layers suffer

The last layer's gradient passes through nothing. The first layer's has been multiplied by a factor for every layer above it, so any systematic shrinking or growth accumulates there.

## Measure it

Gradient size at each layer of a 12-layer network:

```python
import numpy as np
rng = np.random.default_rng(0)
X = rng.normal(size=(64, 100)); target = rng.normal(size=(64, 100))

def gradient_norms(f, df, scale, depth=12):
    W = [rng.normal(size=(100, 100)) * scale for _ in range(depth)]
    hs, zs = [X], []
    for w in W:
        zs.append(hs[-1] @ w)
        hs.append(f(zs[-1]))
    d = (hs[-1] - target) / len(X) * df(zs[-1])
    norms = []
    for i in range(depth - 1, -1, -1):
        norms.append(np.linalg.norm(hs[i].T @ d))
        if i:
            d = (d @ W[i].T) * df(zs[i - 1])
    return norms[::-1]

sig = lambda z: 1 / (1 + np.exp(-z))
relu = (lambda z: np.maximum(z, 0), lambda z: (z > 0).astype(float))
for name, args in (("sigmoid", (sig, lambda z: sig(z) * (1 - sig(z)), 0.1)),
                   ("ReLU, He", (*relu, np.sqrt(2 / 100))),
                   ("ReLU, too large", (*relu, 3 * np.sqrt(2 / 100)))):
    n = gradient_norms(*args)
    print(f"{name:16} layer 1: {n[0]:9.2e}   layer 6: {n[5]:9.2e}   layer 12: {n[-1]:9.2e}")
```

```output
sigmoid          layer 1:  3.30e-07   layer 6:  9.31e-04   layer 12:  6.43e+00
ReLU, He         layer 1:  1.05e+02   layer 6:  4.05e+02   layer 12:  2.15e+02
ReLU, too large  layer 1:  2.29e+12   layer 6:  6.14e+12   layer 12:  3.89e+12
```

With sigmoid, the first layer receives almost nothing: it barely learns while the last layers do. With weights too large, everything is enormous.

## Symptoms

| | Vanishing | Exploding |
| --- | --- | --- |
| loss | stalls early | jumps, then `nan` |
| gradients | tiny in early layers | huge |

## Reading the three networks

In the sigmoid network layer 1 receives 3.3e-07 against 6.43 at layer 12, twenty million times less. With ReLU and He initialisation the layers are within a small factor of each other. With weights too large all are around 10¹². Printing the gradient size per layer is a cheap check when a deep model will not train.

## Remedies

ReLU-like activations, good initialisation, [[Residual and Skip Connections]], normalisation layers, gating in recurrent networks, and [[Gradient Clipping]] for spikes.

Source: Pascanu, Mikolov and Bengio, [On the difficulty of training recurrent neural networks](https://arxiv.org/abs/1211.5063) (2013).

## Practise

<details><summary>Why are recurrent networks especially exposed?</summary>
They multiply by the same weights once per time step, over many steps.
</details>

## Key terms

* **Vanishing gradient:** a signal too small to teach early layers.
