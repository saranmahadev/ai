Most problems are best served by modern methods. A few conditions still favour the older ideas, and it helps to know them.

**You need:** [[Learning Without Backpropagation]], [[Content-Addressable Memory and Capacity]], [[Neuromorphic Hardware]] and [[Extreme Learning Machines]].

## A guide

| Condition | Worth considering |
| --- | --- |
| retrain in milliseconds on a tiny device | random features, reservoir with a linear readout |
| always-on sensing with very little power | spiking models on neuromorphic hardware |
| physical or analogue system as the computer | reservoir computing |
| compress vectors, build codebooks | vector quantization (in wide use) |
| explore unlabelled data visually | self-organizing map, or t-SNE and UMAP |
| images, speech, language with plenty of data | modern deep networks |

## How to use the guide

The left column names a **constraint**, not a kind of data: time to retrain, power, hardware, or the need to explore. If none of these binds you, start with a modern method and do not look back.

## What the comparison below shows

Random features reach 0.982 in 0.03 seconds and a trained network 0.983 in 0.90: the same accuracy, thirty times faster. That is a result about this small problem. On images or language the gap in accuracy would be large and would decide the matter.

## Test, do not assume

Compare against the plain alternative on your data, including training time:

```python no-run
import time
import numpy as np
from sklearn.datasets import load_digits
from sklearn.neural_network import MLPClassifier
d = load_digits()
X, y = d.data / 16, d.target
rng = np.random.default_rng(0)
order = rng.permutation(1797)
tr, te = order[:1200], order[1200:]

t = time.perf_counter()
W, b = rng.normal(0, 1, (64, 500)), rng.normal(0, 1, 500)
H = np.tanh(X @ W + b)
out = np.linalg.solve(H[tr].T @ H[tr] + np.eye(500), H[tr].T @ np.eye(10)[y[tr]])
a = time.perf_counter() - t
acc_a = np.mean((H[te] @ out).argmax(1) == y[te])

t = time.perf_counter()
net = MLPClassifier((100,), max_iter=500, random_state=0).fit(X[tr], y[tr])
b_ = time.perf_counter() - t
print(f"random features: accuracy {acc_a:.3f} in {a:.2f} s")
print(f"trained network: accuracy {net.score(X[te], y[te]):.3f} in {b_:.2f} s")
```

```text
random features: accuracy 0.982 in 0.03 s
trained network: accuracy 0.983 in 0.90 s
```

## Practise

<details><summary>What question should come first?</summary>
What constraint does a standard method fail to meet? Without one, use the standard method.
</details>

## Key terms

* **Baseline:** the standard method a special one must beat.
