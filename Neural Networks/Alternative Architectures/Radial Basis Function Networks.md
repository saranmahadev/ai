An **RBF network** has hidden units that respond to **distance**: each lights up near its own centre. The output is a weighted sum, which can be solved directly.

**You need:** [[The Artificial Neuron and Activation Functions]] and [[Norms and Distance]].

## Local experts

Each unit answers one question: how close is this input to my centre? Far away it is silent. So the network behaves like a committee of local experts, and the output blends those that recognise the input.

## The units

$$\phi_j(x) = e^{-\lVert x - c_j\rVert^2 / (2\sigma^2)}, \qquad y = \sum_j w_j\,\phi_j(x)$$

Choose centres (at data points, or by clustering), then solve for w by least squares. No gradient descent.

## XOR with two centres

```python
import numpy as np
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float)
y = np.array([0, 1, 1, 0])
centres = np.array([[0, 0], [1, 1]], float)

phi = np.exp(-((X[:, None] - centres[None]) ** 2).sum(2))
A = np.c_[phi, np.ones(4)]
w = np.linalg.lstsq(A, y, rcond=None)[0]
for x, f, out in zip(X, phi, A @ w):
    print(f"input {x}  distances seen as {np.round(f, 2)}  output {out:.2f}")
```

```output
input [0. 0.]  distances seen as [1.   0.14]  output 0.00
input [0. 1.]  distances seen as [0.37 0.37]  output 1.00
input [1. 0.]  distances seen as [0.37 0.37]  output 1.00
input [1. 1.]  distances seen as [0.14 1.  ]  output 0.00
```

In the new coordinates the two classes can be split by a straight line.

```bench
id: rbf-xor
title: Move the centres
fallback: Move two centres and change their width and watch XOR become separable.
```

## Reading the XOR table

The points (0,1) and (1,0) are equally far from both centres, so they get identical coordinates, 0.37 and 0.37, while (0,0) and (1,1) sit near one centre each. In these coordinates the classes are separated by a line, which was impossible in the original square.

## The width matters

```python
x = np.linspace(0, 6, 40)
target = np.sin(x)
train = np.arange(0, 40, 3)
for width in (0.1, 1.0, 10.0):
    P = np.exp(-(x[:, None] - x[train][None]) ** 2 / (2 * width ** 2))
    w = np.linalg.solve(P[train] + 1e-6 * np.eye(len(train)), target[train])
    print(f"width {width:4}: error between the training points {np.abs(P @ w - target).mean():.3f}")
```

```output
width  0.1: error between the training points 0.298
width  1.0: error between the training points 0.000
width 10.0: error between the training points 0.056
```

Too narrow and the units say nothing between points; too wide and they all say nearly the same thing. This is the idea behind the [[Kernel Methods|RBF kernel]].

Source: Broomhead and Lowe (1988).

## Practise

<details><summary>How does an RBF unit differ from an ordinary neuron?</summary>
It responds to closeness to a point, not to which side of a plane the input is on.
</details>

## Key terms

* **Centre:** the input at which a unit responds most.
