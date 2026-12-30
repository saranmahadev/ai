One small task, solved with stored memories from this course and with trained networks: recognise digits when half the image is missing.

**You need:** [[Hopfield Networks]] and [[Modern Hopfield Networks and Attention]].

## Why this task

Completing a half-hidden input is exactly what associative memories were designed for, and something an ordinary classifier was never asked to do. It lets the two traditions be compared on equal data.

## The task

Memory: 200 training images. Test: images with the bottom half blanked.

```python
import numpy as np
from sklearn.datasets import load_digits
digits = load_digits()
X, y = digits.data / 16.0, digits.target
rng = np.random.default_rng(0)
order = rng.permutation(1797)
tr, te = order[:1200], order[1200:]

memory, mem_y = X[tr[:200]], y[tr[:200]]
test, test_y = X[te].copy(), y[te]
test[:, 32:] = 0
visible = slice(0, 32)
```

```python
def attention_recall(q, beta):
    d2 = ((q[:, visible, None] - memory[:, visible].T[None]) ** 2).sum(1)
    s = -beta * d2
    a = np.exp(s - s.max(1, keepdims=True))
    a /= a.sum(1, keepdims=True)
    return a                                              # weight on each stored image

for name, beta in (("blurred memory (β = 0.3)", 0.3), ("sharp memory (β = 3)", 3.0), ("nearest memory only", 1000.0)):
    a = attention_recall(test, beta)
    votes = a @ np.eye(10)[mem_y]
    completed = a @ memory
    error = np.mean((completed[:, 32:] - X[te][:, 32:]) ** 2)
    print(f"{name:26} label accuracy {np.mean(votes.argmax(1) == test_y):.3f}   bottom-half error {error:.3f}")
```

```output
blurred memory (β = 0.3)   label accuracy 0.717   bottom-half error 0.071
sharp memory (β = 3)       label accuracy 0.848   bottom-half error 0.044
nearest memory only        label accuracy 0.834   bottom-half error 0.066
```

Now two learned alternatives:

```python
from sklearn.neural_network import MLPClassifier
net = MLPClassifier((100,), max_iter=1000, random_state=0).fit(memory, mem_y)
print(f"network trained on whole images:  {net.score(test, test_y):.3f}")
half = memory.copy(); half[:, 32:] = 0
net2 = MLPClassifier((100,), max_iter=1000, random_state=0).fit(np.r_[memory, half], np.r_[mem_y, mem_y])
print(f"network also trained on halves:   {net2.score(test, test_y):.3f}")
```

```output
network trained on whole images:  0.302
network also trained on halves:   0.811
```

## What to take away

A memory can use whatever part of the query is present, because the comparison is chosen **at recall time**. A network trained only on whole images has not learned to do that. Shown damaged examples, it recovers much of the ability, though here the memory is still ahead.

## Practise

<details><summary>Which would you choose if the damage could be anywhere?</summary>
Either a memory that compares only the pixels known to be present, or a network trained with many kinds of damage, judged on held-out damage patterns.
</details>

## Key terms

* **Completion:** filling in the missing part of a partial input.
