For more than two classes, give each its own linear score and turn the scores into probabilities with softmax. It is also the last layer of most neural classifiers.

**You need:** [[Logistic Regression as a Classifier]] and [[Softmax and Cross-Entropy in Practice]].

## The model

W has one column of weights per class.

$$P = \mathrm{softmax}(XW), \qquad L = -\frac1n\sum_i \ln P_{i,y_i}, \qquad \nabla_W L = \frac1n X^{\mathsf T}(P - Y)$$

Y is the one-hot matrix of true classes. Shapes: X is n × d, W is d × k, P is n × k.

## Why softmax

Three separate scores can be anything. Softmax turns them into positive numbers summing to 1, keeping their order and exaggerating the lead of the largest, so they can be read as probabilities.

## Three classes

```python
import numpy as np
rng = np.random.default_rng(0)
centres = np.array([[0, 2.5], [-2, -1], [2, -1]])
y = rng.integers(0, 3, 600)
X = np.column_stack([np.ones(600), centres[y] + rng.normal(0, 1, (600, 2))])
Y = np.eye(3)[y]

def softmax(Z):
    e = np.exp(Z - Z.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)

W = np.zeros((3, 3))
for step in range(1, 501):
    P = softmax(X @ W)
    if step in (1, 10, 100, 500):
        print(f"step {step:3}  loss {-np.mean(np.log(P[np.arange(600), y])):.3f}  accuracy {np.mean(P.argmax(axis=1) == y):.3f}")
    W -= 0.5 * X.T @ (P - Y) / 600
```

```output
step   1  loss 1.099  accuracy 0.313
step  10  loss 0.173  accuracy 0.965
step 100  loss 0.095  accuracy 0.963
step 500  loss 0.086  accuracy 0.967
```

The first loss is ln 3, a model with no opinion.

## Boundaries

The chosen class is the one with the largest score, so classes i and j meet where (wᵢ − wⱼ)·x = 0: straight lines.

## Redundant weights

Adding the same vector to every column changes no probability.

```python
print(np.allclose(softmax(X @ W), softmax(X @ (W + np.array([[5.0], [1.0], [-3.0]])))))
```

```output
True
```

With two classes, only the difference w₁ − w₀ matters, and softmax regression **is** logistic regression.

## Reading the run

The loss starts at 1.099, ln 3, the value for equal thirds. Ten steps bring it to 0.17. Accuracy then stays near 0.97 while the loss keeps falling: the model becomes more confident without changing many decisions.

## Versus one-against-rest

One could train k separate yes/no models, but their probabilities need not add to 1. Use softmax when exactly one class is true; use separate sigmoids when several labels can be true at once.

## Practise

<details><summary>Parameters for 10 classes and 784 pixels plus intercept?</summary>
7,850.
</details>

## Key terms

* **Multinomial logistic regression:** another name for softmax regression.
