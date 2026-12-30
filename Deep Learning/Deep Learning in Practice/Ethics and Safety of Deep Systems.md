Deep systems bring particular risks: they can **memorise** training data, fail confidently on unfamiliar input, hide why they decide, and be attacked.

**You need:** [[Where AI Goes Wrong]] and [[Fairness Metrics]].

## Why overfitting is a privacy matter

A model is usually more confident on examples it trained on. Anyone who can see its confidence can use that to guess who was in the data, and membership alone can reveal something sensitive, such as having been a patient.

## Memorisation leaks information

A model that fits its training data too well behaves differently on it. An outsider can exploit that to guess **whether a person's record was used** (a membership inference attack, [Shokri and others, 2016](https://arxiv.org/abs/1610.05820)).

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

noisy_labels = y.copy()
flip = rng.random(len(y)) < 0.3
noisy_labels[flip] = rng.integers(0, 10, flip.sum())
members, outsiders = tr[:200], te[:200]

for name, steps in (("stopped early", 100), ("trained long", 4000)):
    m = Net([64, 256, 10])
    fit_classifier(m, X[members], noisy_labels[members], steps)
    def confidence(rows):
        return softmax(m.forward(X[rows]))[np.arange(len(rows)), noisy_labels[rows]]
    a, b = confidence(members), confidence(outsiders)
    cut = np.median(np.r_[a, b])
    guess = (np.sum(a > cut) + np.sum(b <= cut)) / 400
    print(f"{name:13}: attacker right {guess:.0%} of the time (50% is guessing)")
```

```output
stopped early: attacker right 62% of the time (50% is guessing)
trained long : attacker right 88% of the time (50% is guessing)
```

Less overfitting means less leakage. **Differential privacy** ([DP-SGD, 2016](https://arxiv.org/abs/1607.00133)) gives a formal limit, at some cost in accuracy. Large models can also repeat training text verbatim ([Carlini and others, 2020](https://arxiv.org/abs/2012.07805)).

## Reading the two attackers

Against the early-stopped model the attacker is right 62% of the time, only somewhat better than a coin. Against the model trained long, 88%. The same practice that improves test accuracy also reduces leakage, though it does not remove it.

## Other risks and responses

| Risk | Responses |
| --- | --- |
| unfair errors across groups | measure by group, improve data, review use |
| confident on unfamiliar input | detect drift, allow abstaining, keep a human in the loop |
| attacks and misuse | testing, access limits, monitoring |
| opacity | documentation ([model cards](https://arxiv.org/abs/1810.03993)), interpretability, appeal routes |
| energy and cost | right-size the model, report compute |

Ask before building: who is affected, what happens when it is wrong, and can they contest it? [NIST's AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) gives a structure.

## Practise

<details><summary>Why does early stopping help privacy?</summary>
The model memorises less, so members look like non-members.
</details>

## Key terms

* **Membership inference:** guessing whether a record was in the training data.
