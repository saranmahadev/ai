Instead of choosing layer counts and widths by hand, **search** for them: define the possibilities, try candidates, keep what scores best within a budget.

**You need:** [[CNN Architectures: From LeNet to ResNet]] and [[Hyperparameter Tuning]].

## Why automate

The number of possible designs is enormous, and hand-tuning explores only a few, shaped by habit. A search explores more, but only within the space **you** defined.

## Three ingredients

| Ingredient | Examples |
| --- | --- |
| search space | depths, widths, operation types |
| strategy | random, evolution, reinforcement learning, gradients |
| estimate of quality | short training, shared weights, a predictor |

## Random search with a budget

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

fit_rows, val_rows = tr[:900], tr[900:]
def params(sizes):
    return sum(a * b + b for a, b in zip(sizes, sizes[1:]))

tried = []
pick = np.random.default_rng(1)
for _ in range(30):
    hidden = [int(pick.choice([4, 8, 16, 32, 64])) for _ in range(pick.integers(1, 4))]
    sizes = [64] + hidden + [10]
    m = Net(sizes, seed=1)
    fit_classifier(m, X[fit_rows], y[fit_rows], 800)
    score = np.mean(m.forward(X[val_rows]).argmax(1) == y[val_rows])
    test = np.mean(m.forward(X[te]).argmax(1) == y[te])
    tried.append((params(sizes), score, test, hidden))

for budget in (500, 1500, 5000, 20000):
    n, score, test, hidden = max((t for t in tried if t[0] <= budget), key=lambda t: (t[1], -t[0]))
    print(f"budget {budget:6,}: layers {str(hidden):13} {n:5,} parameters  validation {score:.3f}  test {test:.3f}")
```

```output
budget    500: layers [4, 8, 4]       386 parameters  validation 0.717  test 0.680
budget  1,500: layers [16]          1,210 parameters  validation 0.980  test 0.955
budget  5,000: layers [16]          1,210 parameters  validation 0.980  test 0.955
budget 20,000: layers [16]          1,210 parameters  validation 0.980  test 0.955
```

Extra budget stops helping once the network is big enough: the best small candidate also wins the large budgets. Note the separate validation set, since choosing among many candidates on the test set would inflate its score.

## Reading the budgets

The smallest budget forces a narrow design that scores 0.68 on test. From 1,500 upwards the same 16-unit network wins every time, so more budget buys nothing here. Test scores sit a little below validation scores, as expected after choosing on validation.

## Making it affordable

Early work trained every candidate fully, at enormous cost ([Zoph and Le, 2016](https://arxiv.org/abs/1611.01578)). Weight sharing ([ENAS](https://arxiv.org/abs/1802.03268)) and a differentiable relaxation ([DARTS](https://arxiv.org/abs/1806.09055)) cut it greatly. [EfficientNet](https://arxiv.org/abs/1905.11946) combined a searched base network with a rule for scaling it.

Random search is a strong baseline that any method should beat ([Li and Talwalkar, 2019](https://arxiv.org/abs/1902.07638)). Include the real cost in the objective: latency **on the target device**, not only parameter counts.

## Practise

<details><summary>Why can a searched architecture's reported score be optimistic?</summary>
It was selected as the best of many on some data; only untouched data gives a fair estimate.
</details>

## Key terms

* **Search space:** the set of architectures that can be chosen.
