Layer by layer, a trained network re-describes its input so that the task becomes easy. Early features are general; later ones are specific to the task.

**You need:** [[Feature Visualization]] and [[Why Depth Helps]].

## What "representation" means

The same digit can be described as 64 pixel values or as the activations of some layer. A good description puts examples that should be treated alike close together, so that a simple rule can finish the job.

## Watch classes separate

Compare how far apart different digits are with how spread out each digit is, at each layer.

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

net = Net([64, 64, 64, 64, 10])
fit_classifier(net, X[tr], y[tr], 2000)
net.forward(X[te])

def separation(h):
    centres = np.array([h[y[te] == c].mean(0) for c in range(10)])
    within = np.mean([np.linalg.norm(h[y[te] == c] - centres[c], axis=1).mean() for c in range(10)])
    between = np.mean([np.linalg.norm(a - b) for i, a in enumerate(centres) for b in centres[i + 1:]])
    return between / within

for name, h in zip(("pixels", "layer 1", "layer 2", "layer 3", "output"), net.hs):
    print(f"{name:8} separation {separation(h):.2f}")
```

```output
pixels   separation 1.30
layer 1  separation 1.79
layer 2  separation 2.36
layer 3  separation 2.78
output   separation 3.34
```

Classes pull into tighter, better-separated clusters with depth.

## In image networks

First-layer filters look like edges and colour blobs; middle layers respond to textures and parts; late layers to whole objects ([Zeiler and Fergus, 2013](https://arxiv.org/abs/1311.2901)). Similar early features appear across datasets, which is why transfer works.

## Reading the separation

The ratio rises at every step, from 1.30 on raw pixels to 3.34 at the output. No single layer does the work: each makes the classes a little easier to tell apart.

## Cautions

* A single unit often responds to several unrelated things; concepts are frequently spread over directions, not neurons.
* Networks learn whatever predicts the label, including backgrounds and watermarks (**shortcut learning**, [Geirhos and others, 2020](https://arxiv.org/abs/2004.07780)).

## Practise

<details><summary>Why are early layers more reusable?</summary>
Edges and textures are useful for almost any visual task.
</details>

## Key terms

* **Shortcut:** an easy feature that predicts the label for the wrong reason.
