Each bit you remove halves the number of marks on the ruler. Accuracy does not fall steadily as you do so. It holds, and holds, and then collapses, and the useful question is where.

**You need:** [[Outliers and Clipping]].

## Find the edge

Train a small network to read handwritten digits, then round its weights to fewer and fewer bits. The first half of this block is the network; the quantization is the short function near the end.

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

## Reading the table

Down to 4 bits the network barely notices: 15 levels per weight are nearly as good as full precision. At 3 bits it slips. At 2 bits there are only three levels, −s, 0 and s, and it falls apart.

Compare the two columns as well. With plenty of bits it makes no difference how the scales are shared. As bits run out, giving each channel its own scale is what keeps the network alive: 0.446 against 0.082 at 2 bits. Neither is usable, but at 3 bits the same trick is the difference between 92% and 96.5%.

## Why there is a cliff

Rounding errors are small and point in random directions, so within a layer that adds up hundreds of products, most of them cancel. That is why losing three quarters of the bits costs almost nothing. Once an error is as large as the weights themselves, there is nothing left to cancel: the signal is gone.

## What that means for real models

* **8 bits** is close to free for most networks.
* **4 bits** is the usual choice for running language models on small machines. Larger models tolerate it better than small ones, which have less to spare.
* **Below 4** generally needs training with the rounding in place, or a method designed for it.

Given a fixed amount of memory, a bigger model at 4 bits usually beats a smaller one at 16. So the question is rarely "how much does 4-bit hurt?" and more often "what else could I do with this memory?"

A 4-bit model can even be tuned further: [QLoRA](https://arxiv.org/abs/2305.14314) (2023) keeps the large model in 4 bits and trains a small full-precision addition on top ([[LLMs]] covers it).

## What an average hides

Two models with the same score can fail on different inputs. Quantization tends to hurt what the model was least sure of: rare words, less common languages, long calculations. Test those separately, and compare the answers themselves as well as the score.

## Practise

<details><summary>How many different values can a symmetric 3-bit weight take in the code above?</summary>
Seven: the integers from −3 to 3, times the scale.
</details>

<details><summary>A quantized model scores 0.3 points lower on average. Is it safe to ship?</summary>
Not on that alone. Check the cases that matter most to you; a small average drop can hide a large one in a small group.
</details>

## Key terms

* **Bit width:** how many bits each number is stored in.
* **Post-training quantization:** converting an already trained model.
