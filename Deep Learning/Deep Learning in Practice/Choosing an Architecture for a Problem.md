An architecture is a set of **assumptions about the data**. Choose the one whose assumptions are true of your problem, and try something simple first.

**You need:** [[CNN Architectures: From LeNet to ResNet]] and [[Recurrent Neural Networks]].

## What each assumes

| Family | Assumes | Typical data |
| --- | --- | --- |
| MLP | nothing about arrangement | tables, fixed vectors |
| CNN | nearby values relate; patterns recur anywhere | images, audio |
| RNN, state-space | order matters; a summary of the past suffices | streams, sensor signals |
| Transformer | any part may matter to any other | text, and most things with enough data |
| graph network | relations are given | molecules, networks |

## Assumptions are free data

If you already know that a pattern means the same wherever it appears, building that into the network saves it from learning the fact from examples. If the assumption is false, the network cannot unlearn it.

## See an assumption at work

Local filters that pool over position, against raw pixels, when images are **shifted** and when pixels are **scrambled**:

```python
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
digits = load_digits()
rng = np.random.default_rng(0)
order = rng.permutation(1797)
tr, te = order[:1200], order[1200:]

def place(images, seed):                              # each digit at a random spot on 12×12
    r = np.random.default_rng(seed)
    out = np.zeros((len(images), 12, 12))
    for canvas, image in zip(out, images):
        i, j = r.integers(0, 5, 2)
        canvas[i:i + 8, j:j + 8] = image / 16
    return out

filters = rng.normal(0, 1, (200, 9))
filters -= filters.mean(1, keepdims=True)

def local_features(images):                           # 3×3 filters everywhere, then keep the strongest response
    patches = np.stack([images[:, i:i + 3, j:j + 3].reshape(len(images), 9) for i in range(10) for j in range(10)], 1)
    response = np.maximum(patches @ filters.T, 0)
    return np.c_[response.max(1), response.sum(1) / 10]

shuffle = rng.permutation(144)
for label, scramble in (("normal images", False), ("pixels scrambled", True)):
    train, test = place(digits.images[tr], 1), place(digits.images[te], 2)
    if scramble:
        train, test = (a.reshape(len(a), 144)[:, shuffle].reshape(-1, 12, 12) for a in (train, test))
    for name, f in (("raw pixels", lambda a: a.reshape(len(a), 144)), ("local filters", local_features)):
        clf = LogisticRegression(max_iter=20000).fit(f(train), digits.target[tr])
        print(f"{label:17} {name:14} accuracy {clf.score(f(test), digits.target[te]):.2f}")
```

```output
normal images     raw pixels     accuracy 0.34
normal images     local filters  accuracy 0.95
pixels scrambled  raw pixels     accuracy 0.34
pixels scrambled  local filters  accuracy 0.47
```

Where the assumption holds, building it in is worth a lot. Scramble the pixels and most of the advantage goes, because neighbourhoods no longer mean anything. The raw-pixel model scores the same either way: it never used the arrangement.

## A decision order

1. What shape is the data, and what symmetries does the task have?
2. Is there a **pretrained** model for this kind of data? Usually start there.
3. How much labelled data, compute and latency budget?
4. Build the simplest baseline (for tables, often boosted trees), then beat it.

## Practise

<details><summary>5,000 rows of mixed customer columns. Where do you start?</summary>
Gradient-boosted trees or logistic regression, not a deep network.
</details>

## Key terms

* **Inductive bias:** the assumptions a model builds in before seeing data.
