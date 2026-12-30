Networks fail quietly: the code runs and the numbers are just bad. Loss curves and a few cheap tests usually say why.

**You need:** [[The Learning Loop]], [[Learning Curves]] and [[Loss Functions for Deep Networks]].

![Three loss curves: a good rate falls quickly, a small rate falls slowly, a large rate jumps about.](_figures/curves.svg)

## Four runs of one network

```python
import numpy as np

def train(lr=0.3, scale=1.0, shuffle_labels=False, n=300, steps=300, seed=0):
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(n, 2)); y = (np.sum(X ** 2, axis=1) < 1.4).astype(float)[:, None]
    if shuffle_labels:
        y = rng.permutation(y)
    sizes = [2, 16, 16, 1]
    W = [rng.normal(0, scale * np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]
    B = [np.zeros(b) for b in sizes[1:]]
    losses = []
    for step in range(steps):
        hs = [X]
        for i in range(3):
            z = hs[-1] @ W[i] + B[i]
            hs.append(np.maximum(z, 0) if i < 2 else z)
        z = hs[-1]
        losses.append(float(np.mean(np.maximum(z, 0) - z * y + np.log1p(np.exp(-np.abs(z))))))
        d = (1 / (1 + np.exp(-np.clip(z, -500, 500))) - y) / n
        for i in range(2, -1, -1):
            gW, gB = hs[i].T @ d, d.sum(axis=0)
            if i:
                d = (d @ W[i].T) * (hs[i] > 0)
            W[i] -= lr * gW; B[i] -= lr * gB
    return losses

for label, run in (("good", train()), ("rate too small", train(lr=0.003)),
                   ("rate too large", train(lr=3.0)), ("weights far too large", train(scale=8.0))):
    print(f"{label:22} step 1: {run[0]:7.2f}   step 50: {run[49]:6.3f}   step 300: {run[-1]:6.3f}")
```

```output
good                   step 1:    0.89   step 50:  0.257   step 300:  0.046
rate too small         step 1:    0.89   step 50:  0.789   step 300:  0.635
rate too large         step 1:    0.89   step 50:  0.197   step 300:  0.035
weights far too large  step 1:  285.72   step 50:  0.277   step 300:  0.066
```

The large rate spikes again and again. Push it to 8 and the run does not recover: the loss sticks near 0.69, the value for guessing.

## Check the first loss

With two balanced classes and no knowledge, the loss should be about ln 2 = 0.69 (ln K for K classes). A starting loss far above that means outputs that are confidently wrong: look at the initialisation or the input scale.

## Why this test works

A network with thousands of weights can easily store eight examples. If training cannot drive the loss to zero on them, something between input and update is broken, and the problem is small enough to inspect by hand.

## Overfit a handful

```python
for n, shuffled in ((8, False), (8, True)):
    print(f"{n} examples, labels {'shuffled' if shuffled else 'real'}: final loss {train(n=n, shuffle_labels=shuffled, steps=2000)[-1]:.4f}")
```

```output
8 examples, labels real: final loss 0.0002
8 examples, labels shuffled: final loss 0.0002
```

A working model can memorise a few examples, even with random labels. **If it cannot, there is a bug**, and more data will not help.

## A table of symptoms

| Symptom | Look at |
| --- | --- |
| loss is `nan` | rate, log of zero, overflow, bad values in data |
| loss flat from the start | rate, dead ReLUs, gradients not reaching weights, labels |
| loss jumps about | rate too high, batch too small |
| train low, validation high | overfitting, or leakage the other way |
| both high | underfitting, weak features, a bug |
| validation better than training | dropout or augmentation in training, or unlike splits |

## What to log

Training and validation loss, the metric you care about, gradient norm, learning rate, and a few predictions on fixed examples. Look at the inputs exactly as the network receives them.

## Order of work

Get one batch right, overfit a few examples, fit the training set, then work on generalisation. Change one thing at a time.

## Practise

<details><summary>Ten classes, first loss 9.0. Reasonable?</summary>
No: it should be about ln 10 = 2.3.
</details>

## Key terms

* **Sanity check:** a test whose correct result you know in advance.
