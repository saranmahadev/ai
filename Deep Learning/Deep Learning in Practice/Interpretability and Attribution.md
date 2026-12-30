**Attribution** assigns an output to the inputs that produced it. **Integrated gradients** does so with a useful guarantee.

**You need:** [[Feature Visualization]] and [[Interpreting Models]].

## The problem with one gradient

A gradient describes only the immediate neighbourhood; where the output has saturated it can be near zero for features that mattered.

## The bill-splitting picture

The output rose by some amount between a blank image and this one. Attribution shares that rise among the pixels. Walking from blank to image and recording each pixel's effect along the way gives shares that add up to the whole.

## Integrated gradients

Average the gradient along a straight path from a **baseline** x₀ (say a black image) to the input:

$$a_i = (x_i - x_{0,i})\int_0^1 \frac{\partial f(x_0 + t(x - x_0))}{\partial x_i}\,dt$$

The attributions add up to f(x) − f(x₀) (**completeness**).

```bench
id: integrated-gradients
title: Walk from the baseline
fallback: Change the number of steps and see the attributions approach the exact difference in output.
```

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

x = X[te][:1]
label = y[te][:1]
score = lambda a: model.forward(a)[0, label[0]]

print(f"output change from a blank image: {score(x) - score(x * 0):.3f}")
for steps in (1, 5, 50):
    path = np.concatenate([x * (i + 0.5) / steps for i in range(steps)])
    grads = input_gradient(path, np.repeat(label, steps), of="score")
    attribution = x[0] * grads.mean(0)
    print(f"{steps:2} steps: attributions sum to {attribution.sum():.3f}")
plain = x[0] * input_gradient(x, label, of="score")[0]
print(f"gradient × input only:    sums to {plain.sum():.3f}")
```

```output
output change from a blank image: 12.422
 1 steps: attributions sum to 12.085
 5 steps: attributions sum to 12.512
50 steps: attributions sum to 12.411
gradient × input only:    sums to 12.021
```

In this small ReLU network even rough estimates come close; the gap grows where functions saturate.

Source: [Sundararajan and others, 2017](https://arxiv.org/abs/1703.01365).

## Read with care

* The choice of baseline changes the answer.
* [SHAP](https://arxiv.org/abs/1705.07874) and [Grad-CAM](https://arxiv.org/abs/1610.02391) are other views; they can disagree.
* Attribution says **which inputs**, not **what computation**: see [[Mechanistic Interpretability]].

## Practise

<details><summary>What does completeness guarantee?</summary>
That the attributions sum to the change in output from the baseline, not that they are the "true reasons".
</details>

## Key terms

* **Baseline:** the reference input that attributions are measured from.
