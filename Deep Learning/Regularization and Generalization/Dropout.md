During each training step, **dropout** silences a random fraction of units. No unit can rely on a particular partner being there.

**You need:** [[Overfitting and Double Descent]] and [[The Multilayer Feedforward Network]].

## Why it helps

Units that train together can come to depend on each other's quirks, which fits the training data and little else. If a partner may vanish at any step, each unit has to be useful on its own.

## The rule

With drop probability p, multiply each activation by a random 0 or 1, and divide the survivors by 1 − p so the expected value is unchanged (**inverted dropout**). At test time, do nothing.

```python
import numpy as np
rng = np.random.default_rng(0)
h = np.array([2.0, -1.0, 0.5, 4.0])

def dropout(h, p=0.5):
    return h * (rng.random(h.shape) >= p) / (1 - p)

for _ in range(3):
    print(dropout(h) + 0.0)
print("average of 100,000:", np.round(np.mean([dropout(h) for _ in range(100_000)], axis=0), 2))
```

```output
[4. 0. 0. 0.]
[ 4. -2.  1.  8.]
[ 4. -2.  1.  0.]
average of 100,000: [ 2.  -1.   0.5  4. ]
```

Every step trains a different thinned network, all sharing weights; the full network at test time behaves roughly like their average.

## Reading the samples

Each row drops different entries and doubles the survivors, since p = 0.5. Any single sample is badly wrong, and the average of 100,000 returns the original values. That is what lets the full network be used unchanged at test time.

## The noise the next layer sees

The next layer receives a weighted sum of the survivors. Its average is right, but any single value is not.

```python
def with_noise(p, trials=100_000):
    w = np.array([0.5, 1.0, -2.0, 0.5])                  # weights of the next layer
    kept = (rng.random((trials, 4)) >= p) / (1 - p)
    out = (h * kept) @ w
    return out.mean(), out.std()

print("without dropout:", float(h @ np.array([0.5, 1.0, -2.0, 0.5])))
for p in (0.1, 0.5, 0.9):
    mean, spread = with_noise(p)
    print(f"p = {p}: average output {mean:+.2f}, spread {spread:.2f}")
```

```output
without dropout: 1.0
p = 0.1: average output +1.00, spread 0.88
p = 0.5: average output +1.01, spread 2.64
p = 0.9: average output +1.01, spread 7.94
```

The average stays at the undisturbed value, while the spread grows quickly with p. At p = 0.9 the signal is buried in noise, and a network trained like this learns slowly or not at all. Choosing p is choosing how much noise to train through.

## Where and how much

Typically 0.1 to 0.5 after hidden layers; less, or none, with a lot of data. Never on the output. Training loss is noisier and slower to fall.

In PyTorch, `nn.Dropout(0.2)` is active in `model.train()` and off in `model.eval()`. Forgetting `eval()` is a very common bug: predictions come out random.

## When it does not help

* **The model already underfits.** Dropout makes fitting harder, so training error that is too high gets worse.
* **Beside batch normalisation.** The random zeros change the statistics that batch normalisation records in training, and they differ at test time. Try each alone before combining them ([[Batch Normalization]]).

## Uses beyond regularising

Keeping it on at test time and averaging many predictions gives a rough measure of uncertainty ([Gal and Ghahramani, 2015](https://arxiv.org/abs/1506.02142)).

Source: Srivastava and others, [Dropout](https://jmlr.org/papers/v15/srivastava14a.html) (2014).

## Practise

<details><summary>With p = 0.2, by how much are survivors scaled?</summary>
1 / 0.8 = 1.25.
</details>

## Key terms

* **Inverted dropout:** scaling during training so testing needs no change.
