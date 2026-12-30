A **probe** is a simple classifier trained on a layer's activations. If it succeeds, the information is there in an easily readable form.

**You need:** [[What Deep Networks Learn]] and [[Logistic Regression as a Classifier]].

## Why probe

A network's layers are unlabelled numbers. A probe asks a precise question of them: can a simple rule read property X from here?

## Which layer knows what

Train a digit classifier, then probe each layer for four properties.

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

from sklearn.linear_model import LogisticRegression

net = Net([64, 64, 64, 64, 10])
fit_classifier(net, X[tr], y[tr], 2000)
net.forward(X)

properties = {
    "which digit": y,
    "even or odd": y % 2,
    "lots of ink": (X.sum(1) > np.median(X.sum(1))).astype(int),
    "random label": rng.integers(0, 2, len(y)),          # control
}
print(f"{'probe target':13} pixels  layer1  layer2  layer3")
for name, t in properties.items():
    scores = [LogisticRegression(max_iter=3000).fit(h[tr], t[tr]).score(h[te], t[te]) for h in net.hs[:-1]]
    print(f"{name:13} " + "  ".join(f"{s:6.2f}" for s in scores))
```

```output
probe target  pixels  layer1  layer2  layer3
which digit     0.98    0.98    0.98    0.98
even or odd     0.91    0.95    0.96    0.97
lots of ink     0.97    0.92    0.89    0.87
random label    0.50    0.48    0.55    0.48
```

* **Which digit** is already readable from the pixels of such small images, so it cannot show a difference.
* **Even or odd** was never taught, yet becomes easier to read with depth: it follows from the digit.
* **Amount of ink** fades: the task does not care, so deeper layers discard it.
* The **random** control stays at chance, so the probe itself is not inventing the results.

## What a probe does not show

That the model **uses** the information. To test use, change the activation and see whether the output changes (**intervention**). Keep probes simple, and compare with control tasks ([Hewitt and Liang, 2019](https://arxiv.org/abs/1909.03368)).

Source: Alain and Bengio, [linear classifier probes](https://arxiv.org/abs/1610.01644) (2016).

## Practise

<details><summary>Why prefer a linear probe to a large one?</summary>
A large probe can compute the property itself, telling you little about the representation.
</details>

## Key terms

* **Probe:** a small model that reads a property from activations.
