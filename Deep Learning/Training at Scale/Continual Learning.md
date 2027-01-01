A shop adds new products every week. Retraining from scratch each time is expensive, and training on only the new ones makes the network forget the old. **Continual learning** looks for the way between.

**You need:** [[Transfer Learning and Fine-Tuning]] and [[Checkpointing and Reproducibility]].

## Forgetting is total

Teach a classifier the digits two at a time: first 0 and 1, then 2 and 3, and so on. At each stage it sees only the new pair, plus, perhaps, a few kept examples of the old ones.

```python
import numpy as np
from sklearn.datasets import load_digits
X, y = load_digits(return_X_y=True)
X = np.c_[X / 16, np.ones(len(X))]
order = np.random.default_rng(0).permutation(len(y))
train_rows, test_rows = order[:1200], order[1200:]

def train(W, rows, steps=200, lr=0.5):
    W = W.copy()
    for _ in range(steps):
        z = X[rows] @ W
        p = np.exp(z - z.max(1, keepdims=True))
        p /= p.sum(1, keepdims=True)
        p[np.arange(len(rows)), y[rows]] -= 1
        W -= lr * X[rows].T @ p / len(rows)
    return W

def accuracy(W, pair):
    rows = test_rows[np.isin(y[test_rows], pair)]
    return np.mean((X[rows] @ W).argmax(1) == y[rows])

pairs = [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9)]
print("after all five stages      " + "  ".join(f"{a},{b}" for a, b in pairs) + "   average")
for kept in (0, 5, 20):
    W, memory = np.zeros((65, 10)), np.array([], int)
    for pair in pairs:
        new = train_rows[np.isin(y[train_rows], pair)]
        old = np.repeat(memory, max(1, len(new) // max(1, len(memory))))      # show old ones as often as new
        W = train(W, np.r_[new, old])
        memory = np.r_[memory, *[new[y[new] == c][:kept] for c in pair]].astype(int)
    scores = [accuracy(W, p) for p in pairs]
    print(f"keeping {kept:2} of each digit   " + " ".join(f"{s:4.0%}" for s in scores) + f"   {np.mean(scores):5.0%}")
scores = [accuracy(train(np.zeros((65, 10)), train_rows), p) for p in pairs]
print("everything at once         " + " ".join(f"{s:4.0%}" for s in scores) + f"   {np.mean(scores):5.0%}")
```

```output
after all five stages      0,1  2,3  4,5  6,7  8,9   average
keeping  0 of each digit     0%   0%   0%   0%  98%     20%
keeping  5 of each digit    86%  79%  88%  94%  96%     88%
keeping 20 of each digit    80%  90%  89%  94%  96%     90%
everything at once          93%  95%  95%  98%  90%     94%
```

Keeping nothing, the first eight digits are not *worse*, they are **gone**: 0%. All the network's weights are shared, the new examples never mention a 3, and so nothing defends what it knew about 3s.

Now keep just **five** pictures of each digit. The average leaps to nearly 90%. That is the most useful fact about the subject: a tiny memory of the past goes a very long way.

## Three families of answers

* **Replay.** Keep some old examples and mix them in, as above. Simple, and the one to beat.
* **Protect what matters.** Estimate which weights the old tasks depend on and make those stiff. Elastic weight consolidation ([2016](https://arxiv.org/abs/1612.00796)) does this. It needs no old data, and in hard settings such as the one above it does much less well than replay.
* **Add, don't overwrite.** Freeze the old network and give each new task its own small extra part. Nothing can be forgotten. But the model grows, and somebody must say which part to use.

If you may not keep old data, for example for reasons of privacy, a model can sometimes **generate** stand-ins for it.

## The question people skip

Do you need this at all? Retraining on everything gives the best result, as the last row shows, and it is predictable. If it takes an hour a week, do it, and your problem is solved.

Continual learning earns its complexity when

* retraining costs millions, as for large language models;
* the device learns on its own and cannot store much, like a hearing aid;
* the old data is gone or must be deleted.

## Measure both directions

Keep the test sets of **all** earlier tasks, and after each update report two things: how much was lost on the old, and how well the new was learned. A model that refuses to change forgets nothing, and is useless. The tension has a name, the **stability–plasticity dilemma**, and brains face it too: some researchers think that replay during sleep is part of how we solve it.

## Where it goes wrong

* **The memory is not typical.** Five easy examples protect five easy cases. Choose varied ones.
* **The old answer is now wrong.** If a product changes category, replaying the old label teaches yesterday's truth. Sometimes forgetting is the goal.
* **Slow drift.** Each update loses half a point, nobody notices, and after thirty there is a hole. Always compare with the *first* version as well as the last.

## Practise

<details><summary>Why did the old digits fall to exactly 0%, not to chance?</summary>
In later stages every example says "not a 0, not a 1". The network learns never to answer with an old digit at all.
</details>

<details><summary>A model is retrained weekly on all data in 40 minutes. A colleague proposes elastic weight consolidation. Your answer?</summary>
No. Full retraining is affordable, simpler and at least as accurate.
</details>

## Key terms

* **Catastrophic forgetting:** losing old abilities when trained on something new.
* **Replay:** mixing stored old examples into new training.
