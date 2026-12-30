**Augmentation** makes new training examples by changing old ones in ways that keep the label. It teaches the model what should not matter.

**You need:** [[Overfitting and Double Descent]] and [[Data and Features]].

## What the model cannot know

From training data alone, "bars in the top-left are horizontal or vertical" and "bars anywhere are" fit equally well. Augmentation supplies the missing knowledge that position does not matter.

## An experiment

Tell a horizontal bar from a vertical one in an 8×8 image. The training bars only ever appear in the top-left; test bars appear anywhere.

```python
import numpy as np
rng = np.random.default_rng(0)

def bars(n, positions):
    X, y = np.zeros((n, 8, 8)), rng.integers(0, 2, n)
    for img, label in zip(X, y):
        r, c = rng.integers(0, positions, 2)
        if label:
            img[r:r + 4, c] = 1          # vertical
        else:
            img[r, c:c + 4] = 1          # horizontal
    return X + rng.normal(0, 0.2, X.shape), y

def shift(X):
    return np.array([np.roll(img, tuple(rng.integers(0, 8, 2)), axis=(0, 1)) for img in X])

def train(augment, X, y, T, t, steps=1500):
    W = [rng.normal(0, 0.1, (64, 64)), rng.normal(0, 0.1, 64)]
    for _ in range(steps):
        rows = rng.integers(0, len(y), 32)
        B = shift(X[rows]) if augment else X[rows]
        x = B.reshape(32, 64)
        h = np.maximum(x @ W[0], 0)
        d = (1 / (1 + np.exp(-(h @ W[1]))) - y[rows]) / 32
        dh = np.outer(d, W[1]) * (h > 0)
        W[1] -= 0.2 * h.T @ d
        W[0] -= 0.2 * x.T @ dh
    return np.mean((np.maximum(T.reshape(len(t), 64) @ W[0], 0) @ W[1] > 0) == t)

X, y = bars(200, positions=2)
T, t = bars(2000, positions=5)
print(f"no augmentation: {train(False, X, y, T, t):.2f}")
print(f"random shifts:   {train(True, X, y, T, t):.2f}")
```

```output
no augmentation: 0.57
random shifts:   1.00
```

Shifting teaches that position is irrelevant. A network with that built in is better still ([[Convolutional Neural Networks]]).

## By kind of data

| Data | Usual changes |
| --- | --- |
| images | flip, crop, rotate, colour, erase patches |
| audio | noise, speed, masking parts of the spectrogram |
| text | back-translation, rephrasing |

**Mixup** blends two images and their labels ([Zhang and others, 2017](https://arxiv.org/abs/1710.09412)).

## Reading the two scores

Without augmentation the model scores 0.57 on bars elsewhere, little better than guessing, although it learned the training set. With shifted copies it scores 1.00. No new data was collected: the information came from the person who knew which changes keep the label.

## The rule

The label must survive. Flipping a photo of a cat is fine; flipping the digit 2 or a road sign is not. Augment the training set only, after splitting.

## Practise

<details><summary>Which augmentation would harm digit recognition?</summary>
Large rotations: 6 becomes 9.
</details>

## Key terms

* **Invariance:** a change that should not alter the answer.
