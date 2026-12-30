Five runs of the same network on the same data, four of them broken. Learn what each breakage looks like.

**You need:** [[Debugging a Training Run]] and [[Loss Functions]].

## How to read the table

Look at three things in order: the **first** loss, whether it **falls**, and how the test accuracy compares with chance, which is 0.10 with ten classes. Each broken run differs from the healthy one in at least one of these.

## The runs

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

def run(name, inputs=X, labels=y, lr=0.003, sign=1.0):
    model, line = Net([64, 64, 10]), []
    for step in range(1, 601):
        rows = tr[rng.integers(0, len(tr), 32)]
        p = softmax(model.forward(inputs[rows]))
        if step in (1, 100, 600):
            line.append(-np.mean(np.log(p[np.arange(32), labels[rows]] + 1e-12)))
        p[np.arange(32), labels[rows]] -= 1
        model.step(sign * p / 32, lr)
    acc = np.mean(model.forward(inputs[te]).argmax(1) == labels[te])
    print(f"{name:12} loss at step 1: {line[0]:6.2f}   100: {line[1]:6.2f}   600: {line[2]:6.2f}   test {acc:.2f}")

mixed = y.copy()
mixed[tr] = rng.permutation(y[tr])

run("healthy")
run("run A", lr=1.0)
run("run B", inputs=X * 1000)
run("run C", labels=mixed)
run("run D", sign=-1.0)
```

```output
healthy      loss at step 1:   2.51   100:   0.26   600:   0.04   test 0.97
run A        loss at step 1:   2.23   100:   2.28   600:   2.40   test 0.11
run B        loss at step 1:  25.90   100:   2.83   600:   0.86   test 0.95
run C        loss at step 1:   2.51   100:   2.36   600:   2.11   test 0.06
run D        loss at step 1:   2.40   100:  26.77   600:  24.18   test 0.10
```

Decide what is wrong with each before opening the answers.

<details><summary>Run A</summary>
Learning rate far too high (1.0 instead of 0.003): the loss stays high or jumps about.
</details>

<details><summary>Run B</summary>
Inputs a thousand times too large: the very first loss is enormous. Training may still limp to a result, so look at the start.
</details>

<details><summary>Run C</summary>
Training labels do not match their inputs: the network memorises a little, but test accuracy is at chance.
</details>

<details><summary>Run D</summary>
The gradient's sign is flipped: the loss climbs instead of falling.
</details>

## More symptoms

| Symptom | Likely causes |
| --- | --- |
| loss becomes NaN | rate too high, log of zero, overflow in 16-bit |
| loss flat at ln C | no gradient reaching weights, frozen parameters, labels ignored |
| training good, validation poor from the start | different preprocessing, leakage, wrong evaluation mode |
| excellent validation, poor in use | leakage, or data unlike the real thing |
| results differ greatly between runs | too little data, unstable training, unfixed seeds |

## Practise

<details><summary>Which single check catches run C fastest?</summary>
Looking at a handful of inputs together with their labels.
</details>

## Key terms

* **Silent bug:** an error that produces a worse model but no error message.
