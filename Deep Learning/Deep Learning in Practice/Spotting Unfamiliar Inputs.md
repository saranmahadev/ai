Train a network on cats and dogs. Show it a toaster. "Dog, 98%." It has no way of saying "neither". It was never told that there are other things. In use, sooner or later, somebody will show it a toaster.

**You need:** [[How Sure Is the Network]] and [[Anomaly Detection]].

## Why it's so sure

Softmax shares out 100% among the known classes, and there's no box for "none of these". Besides, a network divides the **whole** space among its classes, including the endless parts where it has never seen anything. Far out, its scores become larger, and it gets more certain.

So its probability answers "if it's one of mine, then which?". You need another question first: **is it one of mine?**

## Two ways to measure it

Here a network learns the digits 0 to 7. Then we mix in 8 and 9, which it doesn't know, and pictures of plain noise.

```python
import numpy as np, warnings
from sklearn.datasets import load_digits
from sklearn.metrics import roc_auc_score
from sklearn.neural_network import MLPClassifier
warnings.filterwarnings("ignore")
X, y = load_digits(return_X_y=True); X = X / 16
known = y <= 7; rng = np.random.default_rng(0)
idx = rng.permutation(np.flatnonzero(known)); tr, te = idx[:1000], idx[1000:]
net = MLPClassifier((64,), max_iter=500, random_state=0).fit(X[tr], y[tr])
noise = rng.uniform(0, 1, (400, 64))

def inside(Z):                                                    # the values of the hidden layer
    return np.maximum(Z @ net.coefs_[0] + net.intercepts_[0], 0)
H = inside(X[tr]); centres = np.array([H[y[tr] == c].mean(0) for c in range(8)])
spread = np.linalg.inv(np.cov((H - centres[y[tr]]).T) + 0.1 * np.eye(64))
def strange(Z):                                                   # distance to the nearest class, in units of its usual spread
    d = inside(Z)[:, None] - centres[None]
    return np.einsum("ijk,kl,ijl->ij", d, spread, d).min(1)
unsure = lambda Z: 1 - net.predict_proba(Z).max(1)

print("average confidence:  known", net.predict_proba(X[te]).max(1).mean().round(2), "  8 and 9", net.predict_proba(X[~known]).max(1).mean().round(2),
      "  noise", net.predict_proba(noise).max(1).mean().round(2))
for name, Z in (("8 and 9", X[~known]), ("noise", noise)):
    truth = np.r_[np.zeros(len(te)), np.ones(len(Z))]
    print(f"{name:8} told apart from known digits:  by low confidence {roc_auc_score(truth, np.r_[unsure(X[te]), unsure(Z)]):.2f}"
          f"   by distance {roc_auc_score(truth, np.r_[strange(X[te]), strange(Z)]):.2f}")
```

```output
average confidence:  known 0.98   8 and 9 0.74   noise 0.8
8 and 9  told apart from known digits:  by low confidence 0.96   by distance 0.93
noise    told apart from known digits:  by low confidence 0.91   by distance 1.00
```

* **Low confidence** is the simplest sign, and always worth having as a start ([Hendrycks and Gimpel, 2016](https://arxiv.org/abs/1610.02136)). Strangers tend to get somewhat lower values.
* **Distance:** store where each class usually lies, inside the network. An input far from all of them is suspicious.

1.0 means perfectly told apart, and 0.5 not at all. Neither sign always wins. For 8 and 9, the network's own doubt is the better one here. For noise it's the distance: the network is 80% sure that noise is a digit, and yet noise lies far from all of them. Use both.

## Near and far

Noise is easy: it's far from everything. Hard are strangers that **look like** something known, such as an 8 among 3s and 0s. That is the case that happens in real life: a new kind of rash, a competitor's product, an animal that looks like a dog.

So test with near strangers. Results on noise, or on photos of houses for a network of digits, prove next to nothing.

A good way: leave out one of your own classes in training, and use it as the stranger.

## Setting the alarm

Choose the threshold so that, say, 5% of **known** inputs are rejected by mistake. Then see how many strangers are caught. You can't tune it on strangers, because you don't know which ones will come.

And decide what happens then: ask a person, ask for another picture, or say "I don't know this". A system that simply picks the next best class has gained nothing.

## Can't I just add a class "other"?

You can, and it helps with the things you put into it. But "other" is **everything** else. Whatever you collect, the next stranger will be of another sort. Use it for frequent, known nuisances, such as blurred pictures, and keep a detector for the rest.

## Strange, or only changed?

If one input in a thousand is strange, it's a single stranger. If suddenly one in ten is, then the **world** has changed: a new camera, a new season, new customers ([[Distribution Shift]]). The same score, averaged over a day, gives you that alarm too.

## Practise

<details><summary>Why does low confidence often fail for near strangers?</summary>
They share many features with one class, and the network follows these. An 8 looks a lot like a 3, so it says 3 with conviction.
</details>

<details><summary>A detector catches 99% of strangers. Why may it still be useless?</summary>
Ask how many known inputs it rejects. And ask which strangers it was tested with.
</details>

## Key terms

* **Out-of-distribution input:** one that comes from somewhere else than the training data.
* **Near and far strangers:** similar to a known class, or unlike all of them.
* **Abstaining:** giving no answer, and passing the case on.
