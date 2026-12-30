One unlucky batch can produce a huge gradient and throw the weights far away. **Clipping** caps the step.

**You need:** [[Vanishing and Exploding Gradients]] and [[Gradient Descent]].

## Why the length and not the direction

The direction of a huge gradient is still informative about which way is downhill. Its length is what would fling the weights to a distant place where the model has learned nothing.

## By norm

If the gradient's length exceeds τ, scale it down to length τ. The direction is kept.

$$g \leftarrow g\cdot\min\left(1, \frac{\tau}{\lVert g\rVert}\right)$$

The length is taken over **all** parameters together (global norm).

```python
import numpy as np
g = np.array([0.3, 9.8])
by_norm = g * min(1, 1 / np.linalg.norm(g))
by_value = np.clip(g, -1, 1)
for name, v in (("raw", g), ("by norm", by_norm), ("by value", by_value)):
    print(f"{name:8} {np.round(v, 3)}  angle {np.degrees(np.arctan2(v[1], v[0])):.1f}°")
```

```output
raw      [0.3 9.8]  angle 88.2°
by norm  [0.031 1.   ]  angle 88.2°
by value [0.3 1. ]  angle 73.3°
```

Clipping each component separately changes the direction.

## The cliff

```python
grad = lambda w: 2 * (w - 1) if w < 3 else 200.0          # a loss with a sudden steep wall
for clip in (None, 1.0):
    w, path = 2.9, []
    for step in range(6):
        g = grad(w) if step != 2 else 200.0              # one freak batch
        if clip:
            g = max(-clip, min(clip, g))
        w -= 0.1 * g
        path.append(round(w, 2))
    print(f"clip {clip}: {path}")
```

```output
clip None: [2.52, 2.22, -17.78, -14.03, -11.02, -8.62]
clip 1.0: [2.8, 2.7, 2.6, 2.5, 2.4, 2.3]
```

## Reading the cliff

Without clipping, one steep point sends the value from 2.22 to −17.78, and progress is undone. With clipping at 1.0 and the rate used here, each step moves by 0.1, and the value descends steadily.

## Choosing τ

Log the gradient norm for a while and set τ a little above its typical value; 1.0 is a common start for Transformers. If clipping triggers on nearly every step, the real problem is the learning rate or the data.

In PyTorch: `torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)`, between `backward` and `step`.

## Practise

<details><summary>Does clipping help vanishing gradients?</summary>
No, it only limits large ones.
</details>

## Key terms

* **Global norm:** the length of all gradients taken as one vector.
