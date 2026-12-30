A linear model can only cut its input space with a flat boundary. A **neural network** passes the outputs of several linear units through a non-linear function into another layer, and so can bend the boundary.

**You need:** [[The Perceptron]] and [[Logistic Regression as a Classifier]].

## Why a line cannot do it

Place the four inputs on a square. The two that should answer "true" sit on opposite corners, and so do the two that should answer "false". Any straight line that puts both true corners on one side drags a false corner with them.

## The problem no line can solve

XOR is true when exactly one input is true. Two hidden units solve it, with weights we can choose by hand.

```python
import numpy as np
step = lambda z: (z > 0).astype(int)
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])

h1 = step(X @ [1, 1] - 0.5)        # "at least one"
h2 = step(X @ [1, 1] - 1.5)        # "both"
out = step(h1 - h2 - 0.5)          # "at least one, but not both"
print("hidden:", [(int(a), int(b)) for a, b in zip(h1, h2)])
print("XOR:   ", out.tolist())
```

```output
hidden: [(0, 0), (1, 0), (1, 0), (1, 1)]
XOR:    [0, 1, 1, 0]
```

![The four XOR inputs cannot be split by one line; in the space of the two hidden units they can.](_figures/xor.svg)

The hidden layer **re-describes** the inputs so that a single cut now works. That is the central idea of deep learning: learn the description instead of designing it by hand ([[Feature Engineering]]).

## Reading the hidden values

One hidden unit counts "at least one input is on" and the other "both are on". The inputs (1, 0) and (0, 1) become the **same** point, (1, 0), and in that new picture one line separates the answers: at least one, but not both.

## Why the non-linearity is essential

Two linear layers collapse into one.

```python
rng = np.random.default_rng(0)
W1, W2, x = rng.normal(size=(5, 3)), rng.normal(size=(2, 5)), rng.normal(size=3)
print(np.allclose(W2 @ (W1 @ x), (W2 @ W1) @ x))
```

```output
True
```

A hundred linear layers are still one linear layer.

## What learning adds

Here we chose the weights. Training finds them from examples by gradient descent ([[Backpropagation in General]]).

## Practise

<details><summary>Which hidden unit computes AND?</summary>
The second: it fires only when both inputs are 1.
</details>

## Key terms

* **Hidden layer:** units between input and output.
* **Representation:** the description of the input a layer produces.
