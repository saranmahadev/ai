A neural network's prediction is a short chain: multiply by a matrix, add a bias, apply a non-linear function, repeat.

**You need:** [[Matrix Multiplication]], [[Matrices as Transformations]], [[Functions AI Loves]] and [[Composition and Inverses]].

## The network

Two inputs, two hidden units with ReLU, one sigmoid output:

$$h = \mathrm{ReLU}(W_1x + b_1), \qquad \hat y = \sigma(w_2\cdot h + b_2)$$

![Two inputs feed two hidden units and one output, annotated with the values of the worked example.](_figures/network.svg)

## Step by step

```python
import numpy as np
relu = lambda z: np.maximum(z, 0)
sigmoid = lambda z: 1 / (1 + np.exp(-z))

x = np.array([1.0, 2.0])
W1, b1 = np.array([[0.5, -1.0], [1.0, 0.5]]), np.array([0.0, 0.5])
w2, b2 = np.array([1.0, 0.8]), -1.0

z1 = W1 @ x + b1
h = relu(z1)
z2 = w2 @ h + b2
p = sigmoid(z2)
print("z1", z1, " h", h, " z2", z2, " p", round(float(p), 4))
print("loss if the truth is 1:", round(float(-np.log(p)), 4))
```

```output
z1 [-1.5  2.5]  h [0.  2.5]  z2 1.0  p 0.7311
loss if the truth is 1: 0.3133
```

The first hidden unit came out negative, so ReLU switched it off.

## Follow the shapes

Two inputs become two hidden values, then one score, then one probability. Before reading any numbers, predict the shape at each step. Most mistakes in real code are shapes.

## Many inputs at once

Stack examples as rows and the same weights serve them all.

```python
X = np.array([[1.0, 2.0], [2.0, 0.0], [-1.0, 1.0]])
H = relu(X @ W1.T + b1)
print(H)
print(np.round(sigmoid(H @ w2 + b2), 4))
```

```output
[[0.  2.5]
 [1.  2.5]
 [0.  0. ]]
[0.7311 0.8808 0.2689]
```

(Rows of X are examples, so the matrix is written X W₁ᵀ.)

## Without the bend

Remove ReLU and the two layers multiply into one.

```python
W = w2 @ W1
b = w2 @ b1 + b2
print(W, b, round(float(W @ x + b), 4), round(float(w2 @ (W1 @ x + b1) + b2), 4))
```

```output
[ 1.3 -0.6] -0.6 -0.5 -0.5
```

## Counting

This network has 2×2 + 2 + 2 + 1 = 9 parameters. A layer from m inputs to n outputs has mn + n.

## Practise

<details><summary>What is ReLU of (−3, 4)?</summary>
(0, 4).
</details>

## Key terms

* **Forward pass:** computing the output from the input.
* **Activation:** the non-linear function after a linear step.
