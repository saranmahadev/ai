Train a small **student** to imitate a large **teacher**. The teacher's probabilities say more than a label: which wrong answers are nearly right.

**You need:** [[Model Pruning]] and [[Softmax and Cross-Entropy in Practice]].

![A large teacher and a small student see the same input; the student learns to match the teacher's probabilities.](_figures/distill.svg)

## What a label leaves out

"This is a 1" says nothing about whether it looks a bit like a 7. A teacher's probabilities do, for every example, which tells the student about the shape of the problem.

## Soft targets

Divide the scores by a **temperature** T before the softmax:

```python
import numpy as np
z = np.array([9.0, 5.0, 1.0])                          # scores for "7", "1", "4"
for T in (1, 4):
    p = np.exp(z / T) / np.exp(z / T).sum()
    print(f"T={T}: {np.round(p, 3)}")
```

```output
T=1: [0.982 0.018 0.   ]
T=4: [0.665 0.245 0.09 ]
```

At higher T the student sees that "1" is a far more reasonable mistake than "4".

```bench
id: distill-temp
title: Soften the teacher
fallback: Change the temperature and watch the teacher's probabilities spread out.
```

## Does it help?

A tiny student (8 hidden units) with 100 labelled examples, with and without the teacher's probabilities:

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

teacher = Net([64, 256, 256, 10])
fit_classifier(teacher, X[tr], y[tr], 3000)
accuracy = lambda m: np.mean(m.forward(X[te]).argmax(1) == y[te])
print(f"teacher: {accuracy(teacher):.3f}")

T = 4
for mode in ("labels only", "teacher's probabilities"):
    runs = []
    for seed in range(8):
        few = np.random.default_rng(seed).choice(tr, 100, replace=False)
        student = Net([64, 8, 10], seed + 1)
        for _ in range(2000):
            i = few[rng.integers(0, 100, 32)]
            z = student.forward(X[i])
            if mode == "labels only":
                d = softmax(z)
                d[np.arange(32), y[i]] -= 1
            else:
                d = T * (softmax(z / T) - softmax(teacher.forward(X[i]) / T))
            student.step(d / 32)
        runs.append(accuracy(student))
    print(f"student, {mode:24} {np.mean(runs):.3f}")
```

```output
teacher: 0.992
student, labels only              0.829
student, teacher's probabilities  0.874
```

The same hundred images teach more when each comes with the teacher's full opinion. A teacher can also label **unlabelled** data, which is often the larger gain.

## Reading the students

With the same 100 images the student reaches 0.829 from labels and 0.874 from the teacher's probabilities, while the teacher has 0.992. Distillation narrows the gap but does not close it: the small network cannot represent everything the large one does.

## Uses

Shipping compact versions of big models ([DistilBERT](https://arxiv.org/abs/1910.01108)), and cutting diffusion models from many sampling steps to few. Sources: Hinton, Vinyals and Dean, [Distilling the knowledge in a neural network](https://arxiv.org/abs/1503.02531) (2015).

The student inherits the teacher's mistakes and biases. Check the licence of a model before distilling from it.

## Practise

<details><summary>Why multiply the gradient by T in the code?</summary>
Dividing by T shrinks gradients; the factor keeps the soft-target term at a comparable size.
</details>

## Key terms

* **Soft target:** the teacher's probability distribution used as the label.
