**Backpropagation** applies the chain rule from the loss back through the network, giving every weight its gradient for about the cost of one more pass.

**You need:** [[A Forward Pass by Hand]], [[Chain Rule]], [[Automatic Differentiation]] and [[Gradient Descent]].

## The rules

| Step forward | Gradient backwards |
| --- | --- |
| sigmoid then cross-entropy | δ₂ = p − y |
| z₂ = w₂·h + b₂ | ∂w₂ = δ₂h, ∂b₂ = δ₂, ∂h = δ₂w₂ |
| h = ReLU(z₁) | δ₁ = ∂h where z₁ > 0, else 0 |
| z₁ = W₁x + b₁ | ∂W₁ = δ₁xᵀ, ∂b₁ = δ₁ |

δ₁xᵀ is an **outer product**: one row per hidden unit, one column per input.

## Who is to blame

The loss is shared out backwards. Each weight receives the output's error multiplied by how much that weight influenced the output. A unit that was switched off influenced nothing and receives nothing.

## The same network

```python
import numpy as np
relu = lambda z: np.maximum(z, 0)
sigmoid = lambda z: 1 / (1 + np.exp(-z))
x, y = np.array([1.0, 2.0]), 1.0
params = {"W1": np.array([[0.5, -1.0], [1.0, 0.5]]), "b1": np.array([0.0, 0.5]),
          "w2": np.array([1.0, 0.8]), "b2": np.array(-1.0)}

def forward(q):
    z1 = q["W1"] @ x + q["b1"]
    h = relu(z1)
    p = sigmoid(q["w2"] @ h + q["b2"])
    return z1, h, p, float(-(y * np.log(p) + (1 - y) * np.log(1 - p)))

def backward(q):
    z1, h, p, _ = forward(q)
    d2 = p - y
    d1 = d2 * q["w2"] * (z1 > 0)
    return {"W1": np.outer(d1, x), "b1": d1, "w2": d2 * h, "b2": d2}

grads = backward(params)
for name, g in grads.items():
    print(name, (np.round(g, 4) + 0.0).tolist())      # + 0.0 tidies -0.0
```

```output
W1 [[0.0, 0.0], [-0.2152, -0.4303]]
b1 [0.0, -0.2152]
w2 [0.0, -0.6724]
b2 -0.2689
```

The switched-off unit receives no gradient at all on this example.

## Check against finite differences

Always verify hand-written gradients.

```python
def numeric(name, eps=1e-6):
    out = np.zeros_like(params[name])
    for i in np.ndindex(out.shape):
        keep = params[name][i]
        params[name][i] = keep + eps; up = forward(params)[3]
        params[name][i] = keep - eps; down = forward(params)[3]
        params[name][i] = keep
        out[i] = (up - down) / (2 * eps)
    return out

print(all(np.allclose(numeric(n), grads[n], atol=1e-6) for n in params))
```

```output
True
```

## Take a step

```python
before = forward(params)[3]
for name in params:
    params[name] = params[name] - 0.5 * grads[name]
print(round(before, 4), "->", round(forward(params)[3], 4))
```

```output
0.3133 -> 0.0645
```

## Across many layers

Each layer multiplies the gradient by its weights and activation slopes. Repeated factors below 1 make it **vanish**, above 1 **explode**: the central difficulty of deep networks, taken up in [[Deep Learning]].

## Practise

<details><summary>Why must the forward values be stored?</summary>
The backward rules use h, z₁ and x.
</details>

## Key terms

* **Delta:** the gradient of the loss with respect to a layer's pre-activation.
* **Outer product:** the matrix of all products of two vectors' entries.
