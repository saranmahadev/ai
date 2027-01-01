The gradient says which way is downhill at this exact spot. The **optimiser** decides what to do about it: how far to step, and how much to trust one noisy direction.

**You need:** [[Momentum and Adam]] and [[Gradient Clipping]].

## The narrow valley

Picture a long valley with steep sides and an almost flat floor. The way out is along the floor. But the gradient points mostly at the steep sides, so plain descent bounces from wall to wall and creeps forward. Make the step small enough not to fly up the far wall, and it is far too small for the floor.

Deep networks are full of such valleys: some weights change the loss a great deal, others hardly at all, and one step size has to serve them all. Every optimiser below is an answer to this.

## Three answers, one valley

Here the loss is 1,000 times steeper in one direction than in the other.

```python
import numpy as np
curve = np.array([1000.0, 1.0])
loss = lambda w: 0.5 * np.sum(curve * w ** 2)

def run(kind, lr, steps=100):
    w, m, v = np.array([1.0, 1.0]), np.zeros(2), np.zeros(2)
    for t in range(1, steps + 1):
        g = curve * w
        if kind == "sgd":
            w = w - lr * g
        elif kind == "momentum":
            m = 0.9 * m + g
            w = w - lr * m
        else:
            m = 0.9 * m + 0.1 * g
            v = 0.999 * v + 0.001 * g * g
            w = w - lr * (m / (1 - 0.9 ** t)) / (np.sqrt(v / (1 - 0.999 ** t)) + 1e-8)
    return loss(w)

for kind, lr in (("sgd", 0.0019), ("momentum", 0.0019), ("adam", 0.05)):
    print(f"{kind:9} lr {lr:<7} loss after 100 steps {run(kind, lr):.2e}")
```

```output
sgd       lr 0.0019  loss after 100 steps 3.42e-01
momentum  lr 0.0019  loss after 100 steps 2.03e-02
adam      lr 0.05    loss after 100 steps 8.88e-03
```

* **SGD** steps straight down the gradient. Its step is limited by the steep direction, so the flat one crawls.
* **Momentum** keeps a running direction. Bounces across the valley cancel, and progress along it adds up.
* **Adam** measures the usual gradient size in each direction and divides by it, so steep and flat move at the same pace.

Each was given a reasonable rate of its own, so this compares sensible settings, not identical ones.

| Optimiser | Remembers, for every weight | Step |
| --- | --- | --- |
| SGD | nothing | η g |
| Momentum | a running direction v | η v |
| RMSProp | the running size s of g² | η g / √s |
| Adam | both, corrected for a slow start | η m̂ / (√v̂ + ε) |

What an optimiser remembers costs memory. Adam keeps two numbers for every weight, so its notes take twice the space of the model itself.

## One idea at a time

1. [[Adam, Step by Step]]: where its step size really comes from, and the trouble that can cause.
2. [[AdamW and Weight Decay]]: why adding a penalty the obvious way does not work with Adam.
3. [[Muon]]: treating a layer's weights as a matrix, not as a bag of numbers.

## Choosing

* **AdamW** is the usual default, above all for Transformers. It forgives a badly chosen rate.
* **SGD with momentum** is often as good or better for image networks, once its schedule is tuned.
* **Muon** is worth a trial when a large training run is expensive enough to justify it.

Tune the **learning rate** before you change the optimiser. A well-tuned simple method usually beats a badly tuned clever one, and many published comparisons come down to who was tuned harder.

## Practise

<details><summary>Loss falls fast, then bounces without improving. Is it time for another optimiser?</summary>
First lower the learning rate, or decay it over time. Bouncing at a floor usually means that steps are too large for the valley.
</details>

<details><summary>A model takes 10 GB in memory during training with SGD without momentum. Roughly what does Adam add, if 4 GB of that is weights?</summary>
About 8 GB: two extra numbers per weight, at the same precision.
</details>

## Key terms

* **Optimiser:** the rule that turns gradients into weight changes.
* **Ill-conditioned loss:** one far steeper in some directions than in others.
