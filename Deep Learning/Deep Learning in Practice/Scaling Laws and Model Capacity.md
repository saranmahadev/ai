Across a wide range, a network's loss falls **predictably** as data, parameters and compute grow, roughly as a power law. That lets small experiments inform large ones.

**You need:** [[Overfitting and Double Descent]] and [[Why Depth Helps]].

## Why a fitted curve is useful

If loss follows a smooth curve, a few small runs suggest what a large one will achieve, and whether it is worth the cost.

## Measure one

A noisy-input version of digits, training on more and more examples:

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

noisy = np.clip(X + rng.normal(0, 0.3, X.shape), 0, 1)

def test_loss(n):
    losses = []
    for seed in range(3):
        rows = np.random.default_rng(seed).choice(tr, n, replace=False)
        m = Net([64, 64, 10], seed)
        for _ in range(600):
            i = rows[rng.integers(0, n, 32)]
            p = softmax(m.forward(noisy[i]))
            p[np.arange(32), y[i]] -= 1
            m.step(p / 32)
            for w in m.W:
                w *= 0.995                                # weight decay limits overfitting
        p = softmax(m.forward(noisy[te]))
        losses.append(-np.mean(np.log(p[np.arange(len(te)), y[te]] + 1e-12)))
    return np.mean(losses)

sizes = [50, 100, 200, 400, 800]
losses = [test_loss(n) for n in sizes]
for n, l in zip(sizes, losses):
    print(f"{n:4} examples: test loss {l:.2f}")
slope = np.polyfit(np.log(sizes[:4]), np.log(losses[:4]), 1)[0]
predicted = losses[3] * 2 ** slope
print(f"fit on the first four: loss ∝ n^{slope:.2f} → predicts {predicted:.2f} at 800, measured {losses[4]:.2f}")
```

```output
  50 examples: test loss 1.34
 100 examples: test loss 0.91
 200 examples: test loss 0.81
 400 examples: test loss 0.75
 800 examples: test loss 0.72
fit on the first four: loss ∝ n^-0.27 → predicts 0.62 at 800, measured 0.72
```

The extrapolation was too optimistic. The curve flattens towards a floor that no amount of this data removes, so a single power law stops fitting.

```bench
id: scaling-law
title: A power law on two kinds of axes
fallback: Change the exponent of a power law and compare linear and logarithmic axes.
```

## Reading the extrapolation

The fit on 50 to 400 examples predicted 0.62 at 800; the measurement was 0.72. The points flatten because the added noise in the inputs cannot be learned away. Trust an extrapolation less the further it reaches beyond the data.

## In language models

[Kaplan and others (2020)](https://arxiv.org/abs/2001.08361) fitted such laws for loss against parameters, data and compute. [Hoffmann and others (2022)](https://arxiv.org/abs/2203.15556) found that for a fixed compute budget, data should grow about as fast as model size (roughly 20 tokens per parameter in their setting).

## Cautions

* Laws are fitted to particular architectures, data and ranges.
* A smooth fall in loss does not tell when a particular **ability** will appear.
* Data quality changes the curve.

## Practise

<details><summary>If loss ∝ n^(−0.3), what does 10× more data do?</summary>
Multiplies the (reducible) loss by 10^(−0.3), about one half.
</details>

## Key terms

* **Power law:** y ∝ x^k; a straight line on log–log axes.
