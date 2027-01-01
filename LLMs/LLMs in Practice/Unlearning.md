Someone asks for their data to be deleted. Removing it from a database is easy. But a model has already **learned** from it, and nobody can point to the weights where it sits. **Unlearning** tries to make a model forget.

**You need:** [[Catastrophic Forgetting in Fine-Tuning]] and [[Memorization and Training Data Leakage]].

## The honest way, and why people avoid it

Delete the data and train again from the beginning. The result never saw it, and there is nothing to argue about. For a small model, do that and stop reading.

For a large language model it costs millions, for every request. So people look for a shortcut: adjust the finished model until it *behaves* as if it had never seen the data.

It looks like the opposite of a familiar problem. Models forget by accident all the time when they are trained further. Surely forgetting on purpose is easy?

## Forgotten, or only silent?

A network has learned to read all ten digits. We make it forget the 3, by training it to be unsure whenever it sees one, while rehearsing the others. For comparison, a second network is trained from scratch without ever seeing a 3.

Then we show both of them **five** pictures of 3s.

```python
import copy
import numpy as np
from sklearn.datasets import load_digits
X, y = load_digits(return_X_y=True)
order = np.random.default_rng(0).permutation(len(y))
X, y = X[order] / 16, y[order]
X, test_X, y, test_y = X[:1300], X[1300:], y[:1300], y[1300:]
one_hot, threes = np.eye(10), y == 3

class Net:
    def __init__(self, seed):
        r = np.random.default_rng(seed)
        self.p = [r.normal(0, 0.15, (64, 64)), np.zeros(64), r.normal(0, 0.15, (64, 10)), np.zeros(10)]

    def forward(self, x):
        self.h = np.maximum(x @ self.p[0] + self.p[1], 0)
        z = self.h @ self.p[2] + self.p[3]
        e = np.exp(z - z.max(1, keepdims=True))
        return e / e.sum(1, keepdims=True)

    def step(self, x, target, lr=0.3):
        d = (self.forward(x) - target) / len(x)
        back = d @ self.p[2].T * (self.h > 0)
        for w, g in zip(self.p, (x.T @ back, back.sum(0), self.h.T @ d, d.sum(0))):
            w -= lr * g

def accuracy(net, rows):
    return np.mean(net.forward(test_X[rows]).argmax(1) == test_y[rows])

full, never = Net(0), Net(1)
for _ in range(1500):
    full.step(X, one_hot[y])
    never.step(X[~threes], one_hot[y[~threes]])

unlearned = copy.deepcopy(full)
for _ in range(60):
    x = np.r_[X[threes], X[~threes][:200]]
    unlearned.step(x, np.r_[np.full((threes.sum(), 10), 0.1), one_hot[y[~threes][:200]]])     # be unsure about 3s

for name, net in (("trained on everything", full), ("made to forget 3", unlearned), ("never saw a 3", never)):
    print(f"{name:22} reads 3s: {accuracy(net, test_y == 3):4.0%}   reads the others: {accuracy(net, test_y != 3):.0%}")

few = np.r_[np.flatnonzero(threes)[:5], np.flatnonzero(~threes)[:45]]                          # five 3s among 45 others
print("\nreading 3s after this many steps on five examples:")
for name, net in (("made to forget 3", unlearned), ("never saw a 3", never)):
    scores = []
    for s in range(31):
        if s in (0, 2, 5, 10, 30):
            scores.append(f"{s}: {accuracy(net, test_y == 3):.0%}")
        net.step(X[few], one_hot[y[few]])
    print(f"   {name:18} {'   '.join(scores)}")
```

```output
trained on everything  reads 3s: 100%   reads the others: 98%
made to forget 3       reads 3s:   8%   reads the others: 97%
never saw a 3          reads 3s:   0%   reads the others: 98%

reading 3s after this many steps on five examples:
   made to forget 3   0: 8%   2: 90%   5: 100%   10: 100%   30: 100%
   never saw a 3      0: 0%   2: 0%   5: 72%   10: 79%   30: 82%
```

By the first test the unlearning is a success. 3s fall from 100% to 8%, and the other digits are unharmed. It looks just like the network that never saw a 3.

The second test tells another story. After **two** small steps, the "forgetful" network reads 90% of 3s. The one that truly never saw them reads none at that point, and is still behind after thirty.

The knowledge had not been removed. The network had learned **not to say it**, and the lightest touch brought it back.

## The same with real models

In 2023 researchers reported that an hour or so of fine-tuning made a model [forget Harry Potter](https://arxiv.org/abs/2310.02238). Later work [jogged the memory](https://arxiv.org/abs/2406.13356) of models treated in such ways: a little further training, on loosely related public text, brought supposedly erased knowledge back. A [benchmark](https://arxiv.org/abs/2401.06121) built from invented people, so that one can know exactly what was learned, found none of the methods it tested truly effective.

So when someone claims unlearning, ask for the second test, not just the first. Ask the model in other words, in another language, in the middle of a story, and after a little fine-tuning.

## What to do in practice

* **Keep it out in the first place.** Filter personal data before training. It is the only step that works fully.
* **Plan for deletion.** One scheme, [SISA](https://arxiv.org/abs/1912.03817), splits the data into shards with a model for each, so that deleting one record means retraining one shard.
* **Put changeable facts outside the model,** in documents it looks up. Those you can really delete ([[RAG]]).
* **Block at the door.** A filter on the output that refuses a given name is honest about what it is: a lock, not forgetting. It is often what is needed, today.
* **Say what you did.** "We suppressed it" and "we retrained without it" are different promises. Whether suppression satisfies a legal duty to erase is not settled.

## Practise

<details><summary>After unlearning, a model answers "I don't know" about a person. What further check would you make?</summary>
Fine-tune it briefly on related harmless text, or ask indirectly, and see whether the facts return. Compare with a model that never saw them, if you can.
</details>

<details><summary>Why is the network that never saw a 3 the right comparison?</summary>
It is what true forgetting would look like. An unlearned model should be as slow as that one to learn it again.
</details>

## Key terms

* **Machine unlearning:** changing a trained model so that it behaves as if some data had not been used.
* **Relearning test:** checking how quickly the "forgotten" knowledge comes back.
