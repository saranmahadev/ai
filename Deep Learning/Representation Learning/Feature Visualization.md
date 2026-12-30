What does a unit respond to? Which pixels drove a decision? Gradients with respect to the **input** give first answers, to be read with care.

**You need:** [[Filters, Feature Maps and Channels]] and [[The Artificial Neuron and Activation Functions]].

## A network to look inside

```python
import numpy as np
from sklearn.datasets import load_digits
digits = load_digits()
X, y = digits.data / 16.0, digits.target
rng = np.random.default_rng(0)
order = rng.permutation(len(y))
tr, te = order[:1200], order[1200:]

class Net:
    """A small ReLU network trained with Adam. `linear` lists hidden layers that skip the ReLU."""
    def __init__(self, sizes, seed=0, linear=()):
        r = np.random.default_rng(seed)
        self.W = [r.normal(0, np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]
        self.B = [np.zeros(b) for b in sizes[1:]]
        self.linear, self.state, self.t = set(linear) | {len(self.W) - 1}, {}, 0

    def forward(self, x):
        self.hs = [x]
        for i, (W, B) in enumerate(zip(self.W, self.B)):
            z = self.hs[-1] @ W + B
            self.hs.append(z if i in self.linear else np.maximum(z, 0))
        return self.hs[-1]

    def step(self, d, lr=0.003, frozen=0):               # d is the loss gradient at the output
        self.t += 1
        for i in range(len(self.W) - 1, -1, -1):
            grads = (self.hs[i].T @ d, d.sum(0))
            if i:
                d = d @ self.W[i].T
                if i - 1 not in self.linear:
                    d = d * (self.hs[i] > 0)
            if i < frozen:
                continue
            for j, (p, g) in enumerate(zip((self.W[i], self.B[i]), grads)):
                m, v = self.state.get((i, j), (0, 0))
                m, v = 0.9 * m + 0.1 * g, 0.999 * v + 0.001 * g * g
                self.state[i, j] = (m, v)
                p -= lr * (m / (1 - 0.9 ** self.t)) / (np.sqrt(v / (1 - 0.999 ** self.t)) + 1e-8)

def softmax(z):
    e = np.exp(z - z.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True)

def fit_classifier(net, x, t, steps, lr=0.003, frozen=0):
    for _ in range(steps):
        rows = rng.integers(0, len(t), 32)
        p = softmax(net.forward(x[rows]))
        p[np.arange(32), t[rows]] -= 1
        net.step(p / 32, lr, frozen)

net = Net([64, 32, 10])
fit_classifier(net, X[tr], y[tr], 2000)
print(f"test accuracy {np.mean(net.forward(X[te]).argmax(1) == y[te]):.3f}")

def show(v):
    scale = np.abs(v).max()
    for row in v.reshape(8, 8):
        print("".join(" .:+#"[min(4, int(max(0, x) / scale * 5))] * 2 for x in row))

def input_gradient(x, unit, layer=2):
    net.forward(x[None])
    d = np.eye(net.hs[layer].shape[1])[unit][None]
    for i in range(layer - 1, -1, -1):
        if i < 1:
            return (d @ net.W[0].T)[0]
        d = (d @ net.W[i].T) * (net.hs[i] > 0)
```

```output
test accuracy 0.980
```

## Turning training around

Training holds the input fixed and adjusts weights to reduce the loss. Here the weights are held fixed and the **input** is adjusted, or examined, to see what raises a score.

## Saliency

The gradient of the score for class 3 with respect to each pixel, for one image of a 3:

```python
x = X[te][y[te] == 3][0]
show(x)
print("--- pixels that would raise the score for '3'")
show(input_gradient(x, 3))
```

```output
    ++######
  ..##::::##..
        ++##
      ..##::
      ::##..
        ##++
    ....####
    ######..
--- pixels that would raise the score for '3'
      ..::
    ..    ..::
        ::
      ..::
      ....
          ++++
            ::
  ..  ..  ..
```

## Activation maximisation

Start from grey and climb the gradient to find an input the unit loves:

```python
img = np.full(64, 0.5)
for _ in range(100):
    img = np.clip(img + 0.1 * input_gradient(img, 0) - 0.01 * (img - 0.5), 0, 1)
print("what class '0' likes:")
show(img)
```

```output
what class '0' likes:
  ########    ##
##..########  ##
    ####  ####
  ####    ####
######      ..
    ##    ####::
    ########::
    ####::  ##
```

## Reading the pictures

The first grid shows the digit given. The second shows where adding or removing ink would raise the score for "3", which is not the same as the pixels the network "looked at". The invented "0" is a ragged ring: recognisably related, and nothing like a real digit, because nothing told the search to stay realistic.

## Caution

* Without constraints, such images are often noise-like; good visualisations need regularisation ([Olah and others, 2017](https://distill.pub/2017/feature-visualization/)).
* Some saliency methods produce nearly the same picture for a trained and a **random** network. Test for that ([Adebayo and others, 2018](https://arxiv.org/abs/1810.03292)).
* A plausible picture is not a proof of how the model decides.

## Practise

<details><summary>How would you sanity-check a saliency map?</summary>
Randomise the weights: the map should change completely.
</details>

## Key terms

* **Saliency:** how sensitive an output is to each input value.
