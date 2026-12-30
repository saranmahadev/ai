A change too small to matter to a person can flip a network's answer, if it is chosen with the gradient.

**You need:** [[Feature Visualization]] and [[Image Classification End to End]].

## Why tiny changes add up

Each pixel moves by at most ε, invisible on its own. But every one of 64 moves in the direction that hurts, so their effects on the score add instead of cancelling, as random noise would. With a million pixels the total can be large while each change stays tiny.

## The attack

The **fast gradient sign method** moves every pixel by ε in whichever direction raises the loss:

$$x' = x + \varepsilon\,\mathrm{sign}(\nabla_x L)$$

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

model = Net([64, 64, 10])
fit_classifier(model, X[tr], y[tr], 2000)
accuracy = lambda a, t: np.mean(model.forward(a).argmax(1) == t)

def input_gradient(x, labels, of="loss"):
    """Gradient of the loss (or of the true class score) with respect to the pixels."""
    p = softmax(model.forward(x))
    d = p - np.eye(10)[labels] if of == "loss" else np.eye(10)[labels]
    for i in range(len(model.W) - 1, -1, -1):
        d = d @ model.W[i].T
        if i:
            d = d * (model.hs[i] > 0)
    return d

def attack(a, t, eps):
    return np.clip(a + eps * np.sign(input_gradient(a, t)), 0, 1)

noise = rng.choice([-1.0, 1.0], X[te].shape)
for eps in (0.0, 0.05, 0.1, 0.2):
    print(f"ε={eps:.2f}: random noise {accuracy(np.clip(X[te] + eps * noise, 0, 1), y[te]):.2f}"
          f"   chosen by gradient {accuracy(attack(X[te], y[te], eps), y[te]):.2f}")
```

```output
ε=0.00: random noise 0.98   chosen by gradient 0.98
ε=0.05: random noise 0.98   chosen by gradient 0.83
ε=0.10: random noise 0.97   chosen by gradient 0.46
ε=0.20: random noise 0.91   chosen by gradient 0.01
```

```bench
id: adversarial-attack
title: Nudge every pixel
fallback: Increase the size of a perturbation and watch the prediction change.
```

Random noise of the same size does little. The direction is everything: many tiny pushes add up.

## Defence by training on attacks

```python
before = (accuracy(X[te], y[te]), accuracy(attack(X[te], y[te], 0.1), y[te]))
for step in range(3000):
    rows = tr[rng.integers(0, 1200, 32)]
    batch = attack(X[rows], y[rows], 0.1) if step % 2 else X[rows]
    p = softmax(model.forward(batch))
    p[np.arange(32), y[rows]] -= 1
    model.step(p / 32)
after = (accuracy(X[te], y[te]), accuracy(attack(X[te], y[te], 0.1), y[te]))
print(f"before: clean {before[0]:.2f}, attacked {before[1]:.2f}")
print(f"after:  clean {after[0]:.2f}, attacked {after[1]:.2f}")
```

```output
before: clean 0.98, attacked 0.46
after:  clean 0.99, attacked 0.86
```

**Adversarial training** ([Madry and others, 2017](https://arxiv.org/abs/1706.06083)) buys robustness against the attacks it saw, often at some cost elsewhere.

## Reading the two tables

At ε = 0.10 random noise leaves accuracy at 0.97 and chosen noise at 0.46. After training on attacked images, attacked accuracy is 0.86. It is not restored to 0.98, and a different or stronger attack may do better than this figure suggests.

## Wider picture

Attacks can transfer between models, work on printed objects, and need not see the model's insides. Prompt injection in language-model systems is a related problem of untrusted input ([[Agents]]). Sources: [Szegedy and others, 2013](https://arxiv.org/abs/1312.6199); [Goodfellow and others, 2014](https://arxiv.org/abs/1412.6572).

## Practise

<details><summary>Is a defence proven by surviving one attack?</summary>
No. Test against stronger and adaptive attacks designed for that defence.
</details>

## Key terms

* **Adversarial example:** an input perturbed to cause an error.
