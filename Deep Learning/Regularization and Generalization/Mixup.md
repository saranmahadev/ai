Lay a picture of a cat over a picture of a dog, 70 to 30, and tell the network: "this is 70% cat and 30% dog". The picture looks like a bad dream. Yet networks trained on such blends often do better on real ones.

**You need:** [[Data Augmentation]] and [[Label Smoothing]].

## What happens between the examples?

A network sees examples and is told what they are. About the space **between** them it's told nothing, and it does what it likes there: often a sudden jump from "surely cat" to "surely dog". Such jumps make it nervous. A little noise, and it lands on the other side.

**Mixup** ([Zhang and others, 2017](https://arxiv.org/abs/1710.09412)) fills in the space. Take two random examples and a random share λ, and blend **both** the inputs and the labels:

$$x = \lambda x_1 + (1-\lambda) x_2, \qquad y = \lambda y_1 + (1-\lambda) y_2$$

The message is: halfway between two examples, be halfway between the answers. No knowledge of pictures is needed, which makes it usable for sound and tables too.

```python
import numpy as np
from sklearn.datasets import load_digits
X, y = load_digits(return_X_y=True); X = X / 16
order = np.random.default_rng(0).permutation(len(X)); X, y = X[order], y[order]
Xte, yte = X[400:], y[400:]

def softmax(z):
    e = np.exp(z - z.max(1, keepdims=True)); return e / e.sum(1, keepdims=True)

def train(mix, wrong, seed, steps=2500, hidden=128, rate=0.4):
    r = np.random.default_rng(seed)
    Xtr, ytr = X[:400], y[:400].copy()
    bad = r.random(400) < wrong; ytr[bad] = r.integers(0, 10, bad.sum())
    T = np.eye(10)[ytr]
    W1, W2, b1, b2 = r.normal(0, 0.15, (64, hidden)), r.normal(0, 0.1, (hidden, 10)), np.zeros(hidden), np.zeros(10)
    for _ in range(steps):
        i = r.integers(0, 400, 64); xb, tb = Xtr[i], T[i]
        if mix:
            lam = r.beta(1.0, 1.0, (64, 1)); j = r.permutation(64)
            xb, tb = lam * xb + (1 - lam) * xb[j], lam * tb + (1 - lam) * tb[j]
        h = np.maximum(xb @ W1 + b1, 0); d = (softmax(h @ W2 + b2) - tb) / 64
        back = (d @ W2.T) * (h > 0)
        W2 -= rate * h.T @ d; b2 -= rate * d.sum(0); W1 -= rate * xb.T @ back; b1 -= rate * back.sum(0)
    p = softmax(np.maximum(Xte @ W1 + b1, 0) @ W2 + b2)
    return (p.argmax(1) == yte).mean()

for wrong in (0.0, 0.3):
    a, b = ([train(m, wrong, s) for s in range(4)] for m in (False, True))
    print(f"{wrong:.0%} wrong labels: plain {np.mean(a):.3f}   mixup {np.mean(b):.3f}")
```

```output
0% wrong labels: plain 0.955   mixup 0.965
30% wrong labels: plain 0.742   mixup 0.786
```

## Reading the two rows

With clean labels, there's little between them. With 30% wrong labels, mixup gains about four points. The plain network has room enough to learn every false label by heart. Blends never come twice, so there is nothing to learn by heart, and what remains is what most examples agree on.

## How much to blend

λ is drawn from a Beta(α, α) distribution. A small α gives mostly nearly pure pictures, and α = 1 gives every mixture equally often. 0.2 is a common start for pictures. Too much, and the network **underfits**: even its training error stays high.

## A cut instead of a blend

Ghostly overlays never occur in real life. **CutMix** pastes a **rectangle** of one picture into the other, and shares out the label by area. Every spot then looks natural, and the network can't rely on the head of the cat alone, because the head may be covered. For pictures it often does better than mixup.

## When not

* **Halfway makes no sense.** Half of "the patient has the illness" isn't a label you would want. And the average of two sentences isn't a sentence. For text, blending is done on the vectors inside the network, if at all.
* **Small details decide.** A tiny crack vanishes in a blend, and the label still claims it's there.
* **Exact places.** For finding objects, boxes must be handled too.
* **Don't expect it to add up** with every other remedy. Test it alone, and then together ([[Regularisation Ablations]]).

## Practise

<details><summary>Why is the training accuracy low with mixup, while the test accuracy is high?</summary>
Training is measured on blends, which are much harder than the clean pictures in the test.
</details>

<details><summary>What is left of mixup if you blend the inputs and keep the label of the first one?</summary>
Plain augmentation with odd noise. The network would be told that a picture with 60% dog is a cat.
</details>

## Key terms

* **Mixup:** training on weighted averages of two examples and of their labels.
* **CutMix:** pasting a patch of one picture into another, with the label shared out by area.
