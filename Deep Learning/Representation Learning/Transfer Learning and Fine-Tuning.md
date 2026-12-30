Start from a network already trained on a large task and adapt it to yours. With little data this often wins by a wide margin.

**You need:** [[Autoencoders]] and [[CNN Architectures: From LeNet to ResNet]].

## What is being reused

The early layers of a trained network detect strokes, edges and simple shapes that many tasks need. Reusing them means your few labels are spent only on what is new.

## Three strategies

| Strategy | What trains |
| --- | --- |
| from scratch | everything, from random weights |
| feature extraction | only a new output layer |
| fine-tuning | everything, gently, from the pretrained weights |

## Measure them

Pretrain on digits 0–4 placed at random positions. Then learn 5–9 from a few labels.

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

def place(images, seed):
    """Put each 8×8 digit at a random position on a 12×12 canvas."""
    r = np.random.default_rng(seed)
    out = np.zeros((len(images), 12, 12))
    for canvas, image in zip(out, images):
        i, j = r.integers(0, 5, 2)
        canvas[i:i + 8, j:j + 8] = image.reshape(8, 8)
    return out.reshape(len(images), 144)

source, target, target_test = tr[y[tr] < 5], tr[y[tr] >= 5], te[y[te] >= 5]
Xs = np.concatenate([place(X[source], s) for s in range(20)])
base = Net([144, 128, 64, 5])
fit_classifier(base, Xs, np.concatenate([y[source]] * 20), 6000)

test_x = place(X[target_test], 123)
for n in (25, 100, 300):
    scores = []
    for mode in ("scratch", "frozen", "fine-tune"):
        runs = []
        for seed in range(5):
            few = np.random.default_rng(seed).choice(target, n, replace=False)
            net = Net([144, 128, 64, 5], seed + 1)
            if mode != "scratch":
                net.W[:2] = [w.copy() for w in base.W[:2]]
                net.B[:2] = [b.copy() for b in base.B[:2]]
            fit_classifier(net, place(X[few], seed + 7), y[few] - 5, 400,
                           lr=0.001 if mode == "fine-tune" else 0.003, frozen=2 if mode == "frozen" else 0)
            runs.append(np.mean(net.forward(test_x).argmax(1) == y[target_test] - 5))
        scores.append(f"{mode} {np.mean(runs):.2f}")
    print(f"{n:3} labels:  " + "   ".join(scores))
```

```output
 25 labels:  scratch 0.33   frozen 0.44   fine-tune 0.36
100 labels:  scratch 0.49   frozen 0.55   fine-tune 0.56
300 labels:  scratch 0.75   frozen 0.60   fine-tune 0.75
```

With 25 labels the frozen features win; with 100, fine-tuning draws level or slightly ahead; by 300 training from scratch has caught up. **More data of your own shifts the balance towards adapting more.**

## Reading the three rows

At 25 labels, frozen features lead (0.44 against 0.33 from scratch): there are too few examples to adjust much safely. At 300, frozen is stuck at 0.60 while the others reach 0.75, because the frozen features cannot adapt to what the new digits need. These are single runs on a small task, so read the pattern, not the second decimal.

## In practice

* Use a small learning rate when fine-tuning, or the pretrained knowledge is overwritten.
* Match the preprocessing the model was trained with.
* The further your data is from the source, the less early layers may help. Features in early layers are general and later ones specific ([Yosinski and others, 2014](https://arxiv.org/abs/1411.1792)).

## Practise

<details><summary>You have 200 medical images and an ImageNet model. First thing to try?</summary>
Feature extraction, then careful fine-tuning, judged by cross-validation.
</details>

## Key terms

* **Frozen:** weights that are not updated.
