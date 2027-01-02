A picture shows a cat. The label says: cat 100%, everything else 0%. To please such a label exactly, a network would need an **infinitely** large score. So it never stops pushing, and ends up far too sure of itself. **Label smoothing** asks for a little less: 90% will do.

**You need:** [[Loss Functions for Deep Networks]] and [[Softmax and Cross-Entropy in Practice]].

## A goal that can't be reached

Softmax gives exactly 1 only when one score is infinitely far above the others. Cross-entropy always rewards a bit more distance. So even when every training picture is right, the scores keep growing. The network learns nothing new from it. It only grows louder.

## Ask for less

With K classes and a smoothing of ε, hand out a small share evenly:

$$y_{\text{smooth}} = (1 - \varepsilon)\, y + \frac{\varepsilon}{K}$$

With ε = 0.1 and 10 classes, the right class gets 0.91 and each of the others 0.01. Now there is a best distance between the scores, and it's finite. Once it's reached, the push stops ([Szegedy and others, 2015](https://arxiv.org/abs/1512.00567)).

```python
import numpy as np
from sklearn.datasets import load_digits
X, y = load_digits(return_X_y=True); X = X / 16
rng = np.random.default_rng(0); order = rng.permutation(len(X)); X, y = X[order], y[order]
Xtr, ytr, Xte, yte = X[:300], y[:300].copy(), X[300:], y[300:]
wrong = rng.random(300) < 0.15; ytr[wrong] = rng.integers(0, 10, wrong.sum())      # some labels are mistakes, as in life

def softmax(z):
    e = np.exp(z - z.max(1, keepdims=True)); return e / e.sum(1, keepdims=True)

def train(eps, steps=3000, hidden=100, rate=0.5):
    r = np.random.default_rng(1)
    W1, W2 = r.normal(0, 0.15, (64, hidden)), r.normal(0, 0.1, (hidden, 10))
    b1, b2 = np.zeros(hidden), np.zeros(10)
    T = np.eye(10)[ytr] * (1 - eps) + eps / 10
    for _ in range(steps):
        h = np.maximum(Xtr @ W1 + b1, 0); d = (softmax(h @ W2 + b2) - T) / len(Xtr)
        back = (d @ W2.T) * (h > 0)
        W2 -= rate * h.T @ d; b2 -= rate * d.sum(0); W1 -= rate * Xtr.T @ back; b1 -= rate * back.sum(0)
    return softmax(np.maximum(Xte @ W1 + b1, 0) @ W2 + b2)

for eps in (0.0, 0.03, 0.1):
    p = train(eps); right = p.argmax(1) == yte
    print(f"smoothing {eps:<4}: right {right.mean():.1%}   says it is {p.max(1).mean():.1%} sure   when wrong, {p.max(1)[~right].mean():.0%} sure")
```

```output
smoothing 0.0 : right 77.4%   says it is 90.4% sure   when wrong, 79% sure
smoothing 0.03: right 81.4%   says it is 78.5% sure   when wrong, 56% sure
smoothing 0.1 : right 83.2%   says it is 69.2% sure   when wrong, 45% sure
```

The plain network is surer than it has any right to be: 90% sure, and right 77% of the time. With a little smoothing, confidence and success come close together, and it is less sure of its mistakes. With 0.1 it has become too **modest**. Accuracy improved as well. Some of the labels are wrong, and the network is no longer forced to believe a false label completely.

## What changes inside

With hard labels, pictures of one class may lie anywhere, as long as they are on the right side. With smoothing, every wrong class should be **equally** far away. So the classes draw together into tight, evenly spaced clumps ([Müller and others, 2019](https://arxiv.org/abs/1906.02629)).

That has a price. The network forgets **which** mistakes are almost right: that this 7 looks a bit like a 1. Just this knowledge is what a small network learns from a large one. So a teacher trained with smoothing teaches worse ([[Knowledge Distillation]]).

## When to use it

* **Many classes, plenty of data, some wrong labels:** yes. 0.1 is the usual start, and the table shows that less can be better. It's one argument in most libraries: `CrossEntropyLoss(label_smoothing=0.1)`.
* **You need good probabilities:** it helps, but check with [[Probability Calibration]]. Too much smoothing makes a network too **modest**.
* **The network will be a teacher, or you need its doubts** to spot unfamiliar inputs: better not.

## Practise

<details><summary>With smoothing, can the loss still reach 0?</summary>
No. Even a perfect network keeps some loss, since the labels themselves are uncertain. Don't compare losses with and without smoothing.
</details>

<details><summary>ε = 0.1 and 2 classes. What does the right class get?</summary>
0.9 + 0.1/2 = 0.95.
</details>

## Key terms

* **Label smoothing:** training on labels that are slightly less than certain.
* **Overconfidence:** being surer, on average, than one is right.
