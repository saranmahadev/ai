One small system, start to finish: reading handwritten digits from a poor camera. The same steps apply to large ones.

**You need:** [[Choosing an Architecture for a Problem]], [[Weight Initialization]], [[Overfitting and Double Descent]], [[Debugging a Training Run]] and [[Edge and On-Device Deep Learning]].

![The steps in order: frame, data, train, shrink, abstain, test and monitor.](_figures/pipeline.svg)

## The decisions before any code

What happens to a wrong digit? Here someone's money or post may go astray, so the system is allowed to say "unsure", and success is measured on what it accepts. That one choice shapes every later step.

## 1. Frame it

Input: a noisy 8×8 image. Output: a digit, or **"unsure"** for a person to check. Target: at least 95% correct on accepted images. It must fit in a few kilobytes.

## 2. Data and baseline

Three splits, made once. Noise is added to imitate the camera.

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

noisy = np.clip(X + rng.normal(0, 0.25, X.shape), 0, 1)
fit_rows, val = tr[:900], tr[900:]

from sklearn.linear_model import LogisticRegression
base = LogisticRegression(max_iter=3000).fit(noisy[fit_rows], y[fit_rows])
print(f"split: {len(fit_rows)} train, {len(val)} validation, {len(te)} test")
print(f"baseline (logistic regression): validation {base.score(noisy[val], y[val]):.3f}")
```

```output
split: 900 train, 300 validation, 597 test
baseline (logistic regression): validation 0.867
```

## 3. Train and choose on validation

```python
def augment(rows):
    images = noisy[rows].reshape(-1, 8, 8)
    out = np.array([np.roll(im, tuple(rng.integers(-1, 2, 2)), (0, 1)) if rng.random() < 0.3 else im for im in images])
    return out.reshape(len(rows), 64)

def train(width, use_augment):
    m = Net([64, width, width, 10], seed=1)
    for _ in range(2500):
        rows = fit_rows[rng.integers(0, len(fit_rows), 32)]
        p = softmax(m.forward(augment(rows) if use_augment else noisy[rows]))
        p[np.arange(32), y[rows]] -= 1
        m.step(p / 32)
    return m

def acc(m, rows):
    return np.mean(m.forward(noisy[rows]).argmax(1) == y[rows])

candidates = {(w, a): train(w, a) for w in (16, 64) for a in (False, True)}
for (w, a), m in candidates.items():
    print(f"width {w:2}, shifts {'yes' if a else 'no ':3}: train {acc(m, fit_rows):.3f}  validation {acc(m, val):.3f}")
chosen = max(candidates, key=lambda k: acc(candidates[k], val))
model = candidates[chosen]
print("chosen:", chosen)
```

```output
width 16, shifts no : train 1.000  validation 0.853
width 16, shifts yes: train 0.973  validation 0.843
width 64, shifts no : train 1.000  validation 0.873
width 64, shifts yes: train 1.000  validation 0.873
chosen: (64, False)
```

The network barely beats logistic regression here, and the shifts do not help, since these digits are already centred. Both are worth knowing: the simpler model would be a defensible choice. Nearly perfect training accuracy beside much lower validation accuracy says that more data is what would help most.

## 4. Shrink it

```python
import copy
small = copy.deepcopy(model)
for i, w in enumerate(small.W):
    s = np.abs(w).max(0, keepdims=True) / 127
    small.W[i] = np.round(w / s) * s
n = sum(w.size for w in model.W) + sum(b.size for b in model.B)
print(f"{n:,} parameters: about {n * 4 / 1024:.0f} KB as float32, {n / 1024:.0f} KB as int8")
print(f"validation: float {acc(model, val):.3f}, int8 {acc(small, val):.3f}")
```

```output
8,970 parameters: about 35 KB as float32, 9 KB as int8
validation: float 0.873, int8 0.870
```

## 5. Decide when to abstain

Pick the confidence threshold on **validation** data:

```python
def outcome(rows, threshold):
    p = softmax(small.forward(noisy[rows]))
    keep = p.max(1) >= threshold
    return keep.mean(), np.mean(p.argmax(1)[keep] == y[rows][keep])

for threshold in (0.0, 0.8, 0.95):
    share, right = outcome(val, threshold)
    print(f"threshold {threshold:.2f}: accepts {share:.0%}, of which {right:.1%} correct")
```

```output
threshold 0.00: accepts 100%, of which 87.0% correct
threshold 0.80: accepts 91%, of which 90.8% correct
threshold 0.95: accepts 85%, of which 93.3% correct
```

## 6. Test once

```python
threshold = next(t for t in (0.0, 0.5, 0.8, 0.9, 0.95, 0.99) if outcome(val, t)[1] >= 0.95)
share, right = outcome(te, threshold)
n_kept = int(round(share * len(te)))
half = 1.96 * np.sqrt(right * (1 - right) / n_kept)
print(f"threshold {threshold}: test accepts {share:.0%}; correct {right:.1%} ± {half:.1%}")
```

```output
threshold 0.99: test accepts 79%; correct 95.8% ± 1.8%
```

The test figure meets the target, but its uncertainty reaches below 95%, so report both numbers, and note that one in five images goes to a person.

## 7. Operate

Monitor the share sent to a person and the input statistics: a new camera changes both. Keep the data, code, seed and weights together so the model can be rebuilt, and retest before each replacement.

## Practise

<details><summary>Why must the threshold not be chosen on the test set?</summary>
The test figure would then be tuned to that data and too optimistic.
</details>

## Key terms

* **Abstention:** declining to answer and passing the case on.
