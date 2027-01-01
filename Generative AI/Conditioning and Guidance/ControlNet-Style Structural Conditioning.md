Words cannot say exactly where things go. **ControlNet** adds a second input, such as an edge map or a pose, to an already trained model.

**You need:** [[Classifier Guidance]].

![A trainable copy reads the control image and adds its output to the frozen model through layers that start at zero.](_figures/controlnet.svg)

## Why not just retrain

Training the whole model on edge-map pairs, which are far fewer than the original data, risks losing what it already draws well. Keeping the original frozen protects that knowledge, and the copy starts from a network that already understands images.

## The design

1. **Freeze** the original model, so its knowledge is kept.
2. Make a **trainable copy** of its encoder, which also reads the control image.
3. Join the copy to the original through layers **initialised to zero**.

## Why start at zero

```python
import numpy as np
rng = np.random.default_rng(0)
x, control = rng.normal(size=(2, 8)), rng.normal(size=(2, 8))
frozen = rng.normal(0, 0.3, (8, 8))
branch = rng.normal(0, 0.3, (8, 8))
zero = np.zeros((8, 8))

base = np.tanh(x @ frozen)
combined = base + np.tanh((x + control) @ branch) @ zero
print("identical to the original model at the start:", np.allclose(base, combined))

# yet the zero layer can learn: its gradient is not zero
target = base + 0.1
grad = np.tanh((x + control) @ branch).T @ (2 * (combined - target))
print(f"size of the zero layer's first gradient: {np.abs(grad).mean():.3f}")
```

```output
identical to the original model at the start: True
size of the zero layer's first gradient: 0.148
```

At the first step the combined model behaves exactly like the original, and control is learned gradually without damaging it. The same trick appears in [[Parameter-Efficient Adaptation for Generation]].

Source: [Zhang and others, 2023](https://arxiv.org/abs/2302.05543).

## Reading the two lines

A layer of zeros outputs nothing, so the combined model starts out identical to the original. It can still learn, because the gradient of a zero layer's **weights** depends on its input, which is not zero: here 0.148. Once the weights move, the control begins to have an effect.

## Practise

<details><summary>Why not simply fine-tune the whole model on edge–image pairs?</summary>
With little data it can forget much of what it knew; the frozen original cannot.
</details>

## Key terms

* **Control image:** a spatial guide such as edges, depth or pose.
