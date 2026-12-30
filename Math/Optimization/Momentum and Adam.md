Plain gradient descent forgets each gradient after using it. **Momentum** accumulates them into a velocity. **Adam** also gives every parameter its own step size.

**You need:** [[Gradient Descent]], [[Learning Rate]] and [[Stochastic Gradient Descent]].

## Momentum

$$v \leftarrow \beta v + g, \qquad w \leftarrow w - \eta v$$

v is a decaying sum of past gradients. Where gradients agree it grows, up to g/(1 − β): ten times the plain step for β = 0.9. Where they alternate in sign, they cancel. That is what a narrow valley needs. (Polyak's "heavy ball", 1964.) **Nesterov** momentum evaluates the gradient slightly ahead.

```python
v = 0.0
for t in range(1, 41):
    v = 0.9 * v + 1.0
    if t in (1, 5, 10, 40):
        print(t, round(v, 3))
```

```output
1 1.0
5 4.095
10 6.513
40 9.852
```

## The rolling ball

A ball rolling down a narrow valley does not turn on every bump. Its speed along the valley builds while the side-to-side movement averages out. That is what keeping past gradients does.

## Building Adam

**1. Average the gradient** and **2. its square**, both with decaying memory:

$$m \leftarrow \beta_1 m + (1-\beta_1) g, \qquad s \leftarrow \beta_2 s + (1-\beta_2) g^2$$

**3. Correct the start.** Both begin at zero. After t steps of a constant gradient, m = (1 − β₁ᵗ) g, too small by exactly that factor. So divide:

$$\hat m = m/(1-\beta_1^t), \qquad \hat s = s/(1-\beta_2^t)$$

**4. Step:**

$$w \leftarrow w - \eta\, \hat m / (\sqrt{\hat s} + \epsilon)$$

Dividing by √ŝ scales each parameter's step by its own gradient size, so a rarely or weakly pushed weight still moves. Defaults from the paper: β₁ = 0.9, β₂ = 0.999, ε = 1e-8.

## Compare them

```python
import numpy as np
rng = np.random.default_rng(0)
X = rng.normal(size=(200, 2)) * np.array([3.0, 0.5])     # two features on very different scales
y = X @ np.array([1.0, -2.0]) + rng.normal(0, 0.1, 200)

def loss(w): return float(np.mean((X @ w - y) ** 2))
def grad(w, idx=slice(None)): return 2 * X[idx].T @ (X[idx] @ w - y[idx]) / len(y[idx])

def train(method, rate, beta=0.9, steps=100):
    w, v, m, s = np.zeros(2), 0, 0, 0
    history = []
    for t in range(1, steps + 1):
        history.append(loss(w))
        g = grad(w)
        if method == "gd":
            step = g
        elif method == "momentum":
            v = beta * v + g
            step = v
        else:
            m, s = 0.9 * m + 0.1 * g, 0.999 * s + 0.001 * g ** 2
            step = (m / (1 - 0.9 ** t)) / (np.sqrt(s / (1 - 0.999 ** t)) + 1e-8)
        w = w - rate * step
    return history

# gd and momentum use the best settings known for a quadratic with this curvature
for method, rate, beta in (("gd", 0.111, 0), ("momentum", 0.167, 0.5), ("adam", 0.2, 0.9)):
    h = train(method, rate, beta)
    print(f"{method:9} loss at step 10: {h[9]:8.4f}   30: {h[29]:8.4f}   100: {h[99]:8.4f}")
```

```output
gd        loss at step 10:   2.8885   30:   0.2204   100:   0.0099
momentum  loss at step 10:   4.0215   30:   0.0098   100:   0.0098
adam      loss at step 10:   1.2317   30:   0.0458   100:   0.0100
```

![Loss against step on a log scale for gradient descent, momentum and Adam.](_figures/curves.svg)

Here momentum with well-chosen settings finishes first. For a quadratic with condition number κ, the best plain descent shrinks the error by (κ − 1)/(κ + 1) per step, and the best momentum by (√κ − 1)/(√κ + 1): with κ = 34.5 that is 0.94 against 0.71. Adam, untuned, ripples. A different rate or problem can change the order.

```bench
id: optimizer-race
title: Race the optimisers
fallback: Run plain gradient descent, momentum and Adam on the same surface and compare their paths.
```

## AdamW

Adding λ‖w‖² to the loss puts the penalty through Adam's rescaling, which weakens it for some weights. **AdamW** instead shrinks the weights directly, beside the Adam step. It is the usual choice for transformers.

## Caveats

Adam is not guaranteed to converge (Reddi and others showed a counterexample in 2018), and well-tuned SGD with momentum sometimes generalises better.

## Sources

* Diederik Kingma and Jimmy Ba, [Adam: a method for stochastic optimization](https://arxiv.org/abs/1412.6980), 2014.
* Ilya Loshchilov and Frank Hutter, [Decoupled weight decay regularization](https://arxiv.org/abs/1711.05101), 2017.

## Practise

<details><summary>What is Adam's very first step, in size?</summary>
About η in every coordinate, whatever the gradient's size, since m̂ / √ŝ is ±1.
</details>

## Key terms

* **Momentum:** a decaying sum of past gradients.
* **Bias correction:** undoing the pull of the zero start.
