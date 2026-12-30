The gradient reaching an early layer is a **product** of one factor per later layer. Products of small numbers vanish; products of large ones explode.

**You need:** [[Backpropagation in General]] and [[Weight Initialization]].

## Where the product comes from

The backward recursion multiplies by the weights and by the activation's slope at every layer:

$$\delta^{(l-1)} = \big(\delta^{(l)}W^{(l)\top}\big)\odot f'(z^{(l-1)})$$

A sigmoid's slope is at most 0.25, so ten layers shrink by up to 0.25¹⁰ ≈ 10⁻⁶ before the weights are counted.

## The arithmetic of a long product

Strip the network down to one number per layer, so that the gradient is simply multiplied by the same factor again and again.

```python
for factor in (0.25, 0.9, 1.0, 1.1, 1.5):
    print(f"factor {factor:4}:  after 10 layers {factor ** 10:9.2e}   after 50 layers {factor ** 50:9.2e}")
```

```output
factor 0.25:  after 10 layers  9.54e-07   after 50 layers  7.89e-31
factor  0.9:  after 10 layers  3.49e-01   after 50 layers  5.15e-03
factor  1.0:  after 10 layers  1.00e+00   after 50 layers  1.00e+00
factor  1.1:  after 10 layers  2.59e+00   after 50 layers  1.17e+02
factor  1.5:  after 10 layers  5.77e+01   after 50 layers  6.38e+08
```

A factor only a little below 1 fades slowly, and one only a little above 1 grows without limit. Depth turns small differences into huge ones, so keeping the typical factor near 1 is the aim of good initialisation and normalisation.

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

## Why skip connections help

Give the sigmoid network a path that carries the signal past each layer: the output is the input plus what the layer computes.

```python
def skip_norms(scale, depth=12):              # each layer ADDS to its input: h = h + sigmoid(h @ w)
    rng = np.random.default_rng(0)
    W = [rng.normal(size=(100, 100)) * scale for _ in range(depth)]
    hs, zs = [X], []
    for w in W:
        zs.append(hs[-1] @ w)
        hs.append(hs[-1] + sig(zs[-1]))
    d = (hs[-1] - target) / len(X)              # gradient at the last layer's output
    norms = []
    for i in range(depth - 1, -1, -1):
        local = d * sig(zs[i]) * (1 - sig(zs[i]))
        norms.append(np.linalg.norm(hs[i].T @ local))
        d = d + local @ W[i].T                  # the "d +" is the skip path
    return norms[::-1]

n = skip_norms(0.1)
print(f"sigmoid with skips   layer 1: {n[0]:9.2e}   layer 6: {n[5]:9.2e}   layer 12: {n[-1]:9.2e}")
```

```output
sigmoid with skips   layer 1:  1.96e+01   layer 6:  2.27e+02   layer 12:  3.29e+02
```

In the backward pass the line `d = d + ...` keeps the gradient from the layer above and only adds to it, so it is never forced through a chain of small slopes. The first layer now learns on a footing comparable with the last. This is the idea behind [[Residual and Skip Connections]].

## When the measurement misleads

A healthy average can hide a few layers or units that receive nothing, such as ReLU units stuck at zero. Look at gradients layer by layer, and compare each with the size of the weights it updates: a small gradient on small weights may be fine.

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
