Each trial of a network is expensive, so tuning is about spending a budget well: search the settings that matter, stop bad trials early.

**You need:** [[Hyperparameter Tuning]] and [[Learning Rate Schedules and Warmup]].

## What to tune first

Learning rate, by far. Then batch size and schedule, weight decay, model size, other regularisation. Sample rates on a **logarithmic** scale.

## Why not try a grid

A grid spends most trials repeating a few values of the setting that matters. Random choices give every trial a new learning rate. And a setting that is clearly bad after 100 steps does not deserve 1,600.

## Random search and successive halving

Give many settings a little training, keep the best half, double their budget, repeat ([Hyperband, 2016](https://arxiv.org/abs/1603.06560)).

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

train, val = tr[:900], tr[900:]
pick = np.random.default_rng(1)
configs = [(10 ** pick.uniform(-4.5, -0.5), int(pick.choice([8, 16, 32, 64]))) for _ in range(16)]

def build(config):
    return Net([64, config[1], 10], seed=1)

def score(model):
    return np.mean(model.forward(X[val]).argmax(1) == y[val])

alive, spent, budget = [(c, build(c)) for c in configs], 0, 100
while len(alive) > 1:
    for config, model in alive:
        fit_classifier(model, X[train], y[train], budget, lr=config[0])
        spent += budget
    alive.sort(key=lambda a: -score(a[1]))
    print(f"{len(alive):2} settings trained {budget:3} more steps; best so far {score(alive[0][1]):.3f}")
    alive, budget = alive[: len(alive) // 2], budget * 2

(rate, width), model = alive[0]
print(f"winner: learning rate {rate:.4f}, width {width}, test {np.mean(model.forward(X[te]).argmax(1) == y[te]):.3f}")
print(f"training steps used: {spent:,}   (all 16 for the full length: {16 * 1500:,})")
```

```output
16 settings trained 100 more steps; best so far 0.937
 8 settings trained 200 more steps; best so far 0.967
 4 settings trained 400 more steps; best so far 0.977
 2 settings trained 800 more steps; best so far 0.977
winner: learning rate 0.0021, width 64, test 0.975
training steps used: 6,400   (all 16 for the full length: 24,000)
```

The risk: a setting that starts slowly is dropped before it shows its worth.

## Reading the rounds

The budget goes 1,600 steps per round: 16 settings at 100, then 8 at 200 more, and so on. In total 6,400 steps instead of 24,000. The best score stops rising after the third round, which says the remaining difference between finalists is small.

## Good practice

* Keep a test set out of the loop entirely.
* Compare finalists over several **seeds**.
* Log every trial, including failures.
* Larger models often reuse settings found on smaller ones; verify before relying on them.

## Practise

<details><summary>Why is grid search wasteful?</summary>
It spends trials on many values of settings that do not matter.
</details>

## Key terms

* **Successive halving:** dropping the worse half and giving survivors more budget.
