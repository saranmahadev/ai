**Quantization** stores numbers with fewer bits: typically 8-bit or 4-bit integers instead of 16- or 32-bit floats. The model gets smaller and often faster, at the price of rounding error.

**You need:** [[Floating Point]] and [[Model Pruning]].

## Rounding to a ruler

Imagine a ruler with 255 marks spread over the range of your values. Each number is recorded as its nearest mark. The spacing of the marks, the scale, sets the largest possible error.

## The mapping

Pick a **scale** s, store q = round(x / s) as an integer, and recover x ≈ q·s. The error of a value inside the range is **at most** s/2.

```python
import numpy as np
w = np.array([-0.80, -0.30, 0.00, 0.45, 1.00])
s = np.abs(w).max() / 127                        # symmetric int8
q = np.round(w / s).astype(int)
print("scale     ", round(float(s), 6))
print("stored    ", q)
print("recovered ", np.round(q * s, 4))
print("errors    ", np.round(np.abs(w - q * s), 4), " maximum possible", round(float(s / 2), 4))
```

```output
scale      0.007874
stored     [-102  -38    0   57  127]
recovered  [-0.8031 -0.2992  0.      0.4488  1.    ]
errors     [0.0031 0.0008 0.     0.0012 0.    ]  maximum possible 0.0039
```

```bench
id: quantize-weights
title: Choose the number of bits
fallback: Change the bit width and watch the rounding error of a set of weights.
```

## When the values are all on one side

The mapping above is **symmetric**: zero maps to zero and the range is equal on both sides. Activations after a ReLU are never negative, so half the integers would be wasted. An **asymmetric** mapping adds a **zero point**, the integer that stands for 0.

```python
import numpy as np
a = np.array([0.0, 0.2, 1.5, 3.0, 6.0])          # activations after a ReLU: never negative

sym = np.abs(a).max() / 127                      # signed range, half of it unused
asym = (a.max() - a.min()) / 255                 # unsigned range fitted to the data
zero_point = int(round(-a.min() / asym))
stored = np.round(a / asym).astype(int) + zero_point
print("symmetric step ", round(float(sym), 4))
print("asymmetric step", round(float(asym), 4), " zero point", zero_point)
print("stored         ", stored)
print("recovered      ", np.round((stored - zero_point) * asym, 3))
```

```output
symmetric step  0.0472
asymmetric step 0.0235  zero point 0
stored          [  0   8  64 128 255]
recovered       [0.    0.188 1.506 3.012 6.   ]
```

The step is half as large, so the worst error halves, for the price of one extra number to store and apply. Weights are usually roughly centred on zero and are quantized symmetrically; activations often are not. Their range is not known in advance, so it is measured by running sample data through the model, called **calibration**. If the samples are unlike real inputs, the range is wrong and accuracy drops only in use.

## Outliers

One large value stretches the scale and ruins precision for everyone else:

```python
rng = np.random.default_rng(0)
x = rng.normal(0, 1, 1000)
for name, data in (("no outlier", x), ("one value of 100", np.append(x, 100.0))):
    s = np.abs(data).max() / 127
    err = np.abs(x - np.round(x / s) * s).mean()
    print(f"{name:17} scale {s:.3f}   average error of the ordinary values {err:.3f}")
```

```output
no outlier        scale 0.031   average error of the ordinary values 0.008
one value of 100  scale 0.787   average error of the ordinary values 0.200
```

So give each row or channel **its own scale**.

Another answer is to **clip**: choose a smaller range on purpose and let the rare large values saturate.

```python
r = np.random.default_rng(1)
x = np.append(r.normal(0, 1, 10000), [40.0, -35.0])
for limit in (40.0, 8.0, 3.0, 1.0):
    s = limit / 127
    back = np.clip(np.round(x / s), -127, 127) * s
    print(f"clip at {limit:4}: typical error of ordinary values {np.abs(x - back)[:-2].mean():.4f}, "
          f"error on the largest outlier {abs(x[-2] - back[-2]):5.1f}")
```

```output
clip at 40.0: typical error of ordinary values 0.0773, error on the largest outlier   0.0
clip at  8.0: typical error of ordinary values 0.0157, error on the largest outlier  32.0
clip at  3.0: typical error of ordinary values 0.0069, error on the largest outlier  37.0
clip at  1.0: typical error of ordinary values 0.1655, error on the largest outlier  39.0
```

A tighter limit makes ordinary values more accurate and outliers worse, and clipping too hard (at 1) damages ordinary values as well, since many of them exceed the limit. Whether an outlier may be clipped depends on the model: in large language models a few very large activations often matter a great deal, which is why the methods below treat them separately.

## How few bits can a network take?

```python
import numpy as np
from sklearn.datasets import load_digits
digits = load_digits()
X, y = digits.data / 16.0, digits.target
rng = np.random.default_rng(0)
order = rng.permutation(len(y))
tr, te = order[:1200], order[1200:]

class Net:
    """A small ReLU network trained with Adam. `linear` lists hidden layers that skip the ReLU."""
    def __init__(self, sizes, seed=0, linear=()):
        r = np.random.default_rng(seed)
        self.W = [r.normal(0, np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]
        self.B = [np.zeros(b) for b in sizes[1:]]
        self.linear, self.state, self.t = set(linear) | {len(self.W) - 1}, {}, 0

    def forward(self, x):
        self.hs = [x]
        for i, (W, B) in enumerate(zip(self.W, self.B)):
            z = self.hs[-1] @ W + B
            self.hs.append(z if i in self.linear else np.maximum(z, 0))
        return self.hs[-1]

    def step(self, d, lr=0.003, frozen=0):               # d is the loss gradient at the output
        self.t += 1
        for i in range(len(self.W) - 1, -1, -1):
            grads = (self.hs[i].T @ d, d.sum(0))
            if i:
                d = d @ self.W[i].T
                if i - 1 not in self.linear:
                    d = d * (self.hs[i] > 0)
            if i < frozen:
                continue
            for j, (p, g) in enumerate(zip((self.W[i], self.B[i]), grads)):
                m, v = self.state.get((i, j), (0, 0))
                m, v = 0.9 * m + 0.1 * g, 0.999 * v + 0.001 * g * g
                self.state[i, j] = (m, v)
                p -= lr * (m / (1 - 0.9 ** self.t)) / (np.sqrt(v / (1 - 0.999 ** self.t)) + 1e-8)

def softmax(z):
    e = np.exp(z - z.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True)

def fit_classifier(net, x, t, steps, lr=0.003, frozen=0):
    for _ in range(steps):
        rows = rng.integers(0, len(t), 32)
        p = softmax(net.forward(x[rows]))
        p[np.arange(32), t[rows]] -= 1
        net.step(p / 32, lr, frozen)

import copy

model = Net([64, 128, 64, 10])
fit_classifier(model, X[tr], y[tr], 3000)
accuracy = lambda m: np.mean(m.forward(X[te]).argmax(1) == y[te])

def quantize(w, bits, per_channel):
    top = 2 ** (bits - 1) - 1
    s = np.abs(w).max(axis=0 if per_channel else None, keepdims=True) / top
    return np.round(w / s) * s

for bits in (8, 4, 3, 2):
    scores = []
    for per_channel in (False, True):
        m = copy.deepcopy(model)
        m.W = [quantize(w, bits, per_channel) for w in m.W]
        scores.append(accuracy(m))
    print(f"{bits} bits:  one scale per layer {scores[0]:.3f}   one per channel {scores[1]:.3f}")
```

```output
8 bits:  one scale per layer 0.988   one per channel 0.990
4 bits:  one scale per layer 0.978   one per channel 0.985
3 bits:  one scale per layer 0.920   one per channel 0.965
2 bits:  one scale per layer 0.082   one per channel 0.446
```

8 bits is nearly free here, and finer scales matter as bits run out.

## Reading the tables

With one outlier of 100 the scale grows from 0.031 to 0.787 and the ordinary values are 25 times less accurate. In the accuracy table, 8 bits costs nothing, 4 bits about a point, and 2 bits destroys the network (0.082) unless each channel has its own scale (0.446), and even that is unusable.

## In practice

* **Post-training quantization:** convert a finished model, using sample data to choose activation ranges.
* **Quantization-aware training:** simulate rounding during training; better at very low bit widths.
* For large language models, methods such as [LLM.int8()](https://arxiv.org/abs/2208.07339), [GPTQ](https://arxiv.org/abs/2210.17323) and [AWQ](https://arxiv.org/abs/2306.00978) handle outliers and reach 4 bits. [QLoRA](https://arxiv.org/abs/2305.14314) fine-tunes on top of a 4-bit model.

Always re-evaluate on your own task; an average score can hide damage to particular cases.

## Practise

<details><summary>Can the rounding error of an in-range value equal half the scale?</summary>
Yes, when it lies exactly midway between two levels; it cannot exceed it.
</details>

## Key terms

* **Scale:** the step between neighbouring representable values.
