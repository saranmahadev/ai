When a model has adjustable numbers and a smooth loss, it learns by a loop: **predict, measure, compute the gradient, nudge**, and repeat.

**You need:** [[What Is Machine Learning]], [[Gradient Descent]] and [[Learning Rate]].

![A cycle of four steps: predict, measure the loss, compute the gradient, update the parameters.](_figures/loop.svg)

## Walking downhill in fog

You cannot see the whole landscape of the loss, only the slope under your feet. So take a small step downhill, look again, and repeat.

## The loop in code

For a line fitted by mean squared error:

```python
import numpy as np
x = np.array([1.0, 2, 3])
y = np.array([2.0, 3, 5])
w = b = 0.0
for step in range(4):
    error = w * x + b - y                                   # predict
    loss = np.mean(error ** 2)                              # measure
    dw, db = 2 * np.mean(error * x), 2 * np.mean(error)     # gradient
    print(f"step {step}  w {w:.3f}  b {b:.3f}  loss {loss:.3f}")
    w, b = w - 0.1 * dw, b - 0.1 * db                       # nudge
```

```output
step 0  w 0.000  b 0.000  loss 12.667
step 1  w 1.533  b 0.667  loss 0.216
step 2  w 1.369  b 0.587  loss 0.067
step 3  w 1.390  b 0.588  loss 0.065
```

## Batches and epochs

With millions of examples, each step uses a small random **batch**. One pass through all the data is an **epoch**. Batch gradients are noisy but cheap.

```python
rng = np.random.default_rng(0)
X = rng.uniform(0, 1, 1000)
Y = 3 * X + 1 + rng.normal(0, 0.1, 1000)
w = b = 0.0
for epoch in range(1, 21):
    for batch in np.array_split(rng.permutation(1000), 50):
        error = w * X[batch] + b - Y[batch]
        w -= 0.2 * 2 * np.mean(error * X[batch])
        b -= 0.2 * 2 * np.mean(error)
    if epoch in (1, 5, 20):
        print(f"epoch {epoch:2}  w {w:.2f}  b {b:.2f}")
```

```output
epoch  1  w 2.47  b 1.27
epoch  5  w 2.99  b 0.98
epoch 20  w 3.01  b 1.02
```

```bench
id: learning-loop
title: The learning loop
fallback: Step or play the training loop on a line and change the learning rate.
```

**Try this**

1. Step a few times and watch the loss.
2. Raise the learning rate until it diverges.

## Reading the steps

The loss falls from 12.667 to 0.216 in one step and then creeps to 0.065. The first step fixes the large error; later ones fine-tune. A loss that stops at 0.065 rather than zero means the data does not lie exactly on a line.

## When to stop

Stop when validation loss stops improving (**early stopping**), even if training loss is still falling.

Not every method uses this loop: decision trees and nearest neighbours learn differently.

## Practise

<details><summary>1,000 examples in batches of 20: how many updates per epoch?</summary>
50.
</details>

## Key terms

* **Batch:** the examples used for one update.
* **Epoch:** one pass over the training data.
