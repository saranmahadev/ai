A residual block computes y = x + F(x): the layers learn only a **change** to their input, and the input also passes straight through.

**You need:** [[CNN Architectures: From LeNet to ResNet]] and [[Vanishing and Exploding Gradients]].

![The input goes both through two layers and around them, and the two paths are added.](_figures/residual.svg)

## The problem it solved

Deeper plain networks had higher **training** error than shallower ones (He and others, [2015](https://arxiv.org/abs/1512.03385)). That is not overfitting: the optimiser failed to find even "copy the shallow network and do nothing else". With skips, doing nothing is just F = 0.

## Why "change" is easier to learn

A stack of layers that should leave its input alone must learn to reproduce it exactly, which is not easy with non-linearities in the way. With a skip, leaving it alone means outputting zero, which small weights already do.

## The gradient gets through

$$\frac{\partial y}{\partial x} = I + \frac{\partial F}{\partial x}$$

```python
import numpy as np
rng = np.random.default_rng(0)

def first_layer_gradient(depth, residual, n=64):
    W = [rng.normal(0, 0.5 / np.sqrt(n), (n, n)) for _ in range(depth)]
    h, masks = rng.normal(size=(32, n)), []
    for w in W:
        z = h @ w
        masks.append(z > 0)
        f = np.maximum(z, 0)
        h = h + f if residual else f
    d = np.ones_like(h) / 32
    for w, m in zip(W[::-1], masks[::-1]):
        back = (d * m) @ w.T
        d = d + back if residual else back
    return np.linalg.norm(d)

for depth in (5, 20, 50):
    print(f"{depth:2} layers: plain {first_layer_gradient(depth, False):9.2e}   residual {first_layer_gradient(depth, True):9.2e}")
```

```output
 5 layers: plain  1.25e-02   residual  2.96e+00
20 layers: plain  5.59e-09   residual  5.81e+01
50 layers: plain  1.04e-22   residual  4.85e+04
```

The plain gradient dies. The residual one survives, but here grows with depth, which is one reason residual blocks come paired with normalisation.

## Reading the gradients

At 50 layers the plain network's gradient is 1.04e-22, effectively zero. The residual one is 4.85e+04: it gets through, and it also grows, which is why the block normalises inside F.

## Details

* If the shape changes, the skip uses a 1×1 convolution.
* **Pre-activation** puts normalisation and ReLU inside F, keeping the skip path clean ([He and others, 2016](https://arxiv.org/abs/1603.05027)).
* **DenseNet** concatenates earlier features instead of adding them.

## Practise

<details><summary>What does a residual block compute if all weights in F are zero?</summary>
Its input, unchanged.
</details>

## Key terms

* **Skip connection:** a path that bypasses some layers.
