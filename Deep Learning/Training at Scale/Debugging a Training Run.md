Networks fail quietly: the code runs and the result is merely bad. A fixed order of checks finds most bugs quickly.

**You need:** [[Vanishing and Exploding Gradients]] and [[Learning Rate Schedules and Warmup]].

## Why the order

Each check is cheap and rules out a whole family of bugs before the next, more expensive one. A week of training on mislabelled data is found by the first item in a minute.

## Check in this order

1. **Data:** look at actual inputs and labels as the model receives them.
2. **Loss at the start:** with C balanced classes it should be near ln C.
3. **Overfit one small batch:** the loss should go to nearly zero.
4. **Gradients:** check one numerically if you wrote them.
5. **Then** train on everything, watching training and validation curves.

Karpathy's [recipe for training neural networks](https://karpathy.github.io/2019/04/25/recipe/) (2019) expands on this.

## Run the checks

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

def loss(model, rows):
    p = softmax(model.forward(X[rows]))
    return -np.mean(np.log(p[np.arange(len(rows)), y[rows]] + 1e-12))

model = Net([64, 64, 10])
print(f"initial loss {loss(model, tr):.2f}   expected about ln 10 = {np.log(10):.2f}")

few = tr[:16]
for _ in range(200):
    p = softmax(model.forward(X[few]))
    p[np.arange(16), y[few]] -= 1
    model.step(p / 16)
print(f"after 200 steps on 16 examples: loss {loss(model, few):.4f}")
```

```output
initial loss 2.45   expected about ln 10 = 2.30
after 200 steps on 16 examples: loss 0.0046
```

A **gradient check** compares your gradient with a finite difference:

```python
model = Net([64, 16, 10])
rows = tr[:8]
p = softmax(model.forward(X[rows]))
p[np.arange(8), y[rows]] -= 1
before = model.W[1][3, 2]
model.forward(X[rows])
mine = (model.hs[1].T @ (p / 8))[3, 2]
h = 1e-5
model.W[1][3, 2] = before + h; up = loss(model, rows)
model.W[1][3, 2] = before - h; down = loss(model, rows)
model.W[1][3, 2] = before
print(f"backpropagation {mine:.6f}   finite difference {(up - down) / (2 * h):.6f}")
```

```output
backpropagation -0.069208   finite difference -0.069208
```

Worked broken runs are in [[A Debugging Casebook]].

## Reading the output

The starting loss 2.45 is close to ln 10 = 2.30, so the output layer begins nearly undecided, as it should. Sixteen examples reach a loss of 0.0046, so gradients flow from the loss to the weights. The two gradient values agree to six figures.

## Practise

<details><summary>The initial loss is 30 with 10 classes. What does that suggest?</summary>
The outputs start far too large or confident: check initialisation and input scaling.
</details>

## Key terms

* **Sanity check:** a quick test whose correct answer is known.
