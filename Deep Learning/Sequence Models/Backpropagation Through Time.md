Unroll the recurrent network into one long network with shared weights, then backpropagate. The length of the sequence is its depth.

**You need:** [[Recurrent Neural Networks]] and [[Backpropagation by Hand]].

## The product

$$\frac{\partial h_T}{\partial h_k} = \prod_{t=k+1}^{T} \operatorname{diag}(1-h_t^2)\,W_{hh}$$

One factor per step, and the same matrix each time. Its size shrinks or grows roughly geometrically.

## Why a repeated factor is so unstable

Multiplying by 0.8 eighty times gives about 2e-8, and by 1.2 eighty times about 2e6. A feedforward network has different matrices at each layer, which may partly balance. A recurrent one applies the **same** matrix, so any tendency compounds.

## Measure it

How much does the state at the first step affect the state T steps later?

```python
import numpy as np
rng = np.random.default_rng(0)
Q = np.linalg.qr(rng.normal(size=(32, 32)))[0]           # all singular values 1

def influence(scale, T, nonlinear=True):
    h, J = rng.normal(size=32) * 0.1, np.eye(32)
    for _ in range(T):
        z = scale * Q @ h + rng.normal(0, 0.1, 32)
        h = np.tanh(z) if nonlinear else z
        J = (1 - h ** 2 if nonlinear else np.ones(32))[:, None] * (scale * Q) @ J
    return np.linalg.norm(J, 2)

for scale in (0.8, 1.0, 1.2):
    print(f"weights ×{scale}: " + "   ".join(f"T={T}: {influence(scale, T):8.1e}" for T in (5, 20, 80)))
print("linear, ×1.2:   " + "   ".join(f"T={T}: {influence(1.2, T, False):8.1e}" for T in (5, 20, 80)))
```

```output
weights ×0.8: T=5:  3.2e-01   T=20:  8.5e-03   T=80:  3.9e-09
weights ×1.0: T=5:  9.5e-01   T=20:  5.0e-01   T=80:  1.4e-02
weights ×1.2: T=5:  2.3e+00   T=20:  5.3e+00   T=80:  7.5e+00
linear, ×1.2:   T=5:  2.5e+00   T=20:  3.8e+01   T=80:  2.2e+06
```

With small weights the influence vanishes. With large weights and no tanh it explodes; tanh's saturation slows that growth enormously but does not give reliable control.

## Reading the table

At weights ×0.8 the first state's influence after 80 steps is 3.9e-09: the network cannot learn from an error there about what happened at the start. Without tanh and ×1.2 it is 2.2e+06, and one such gradient would wreck the weights.

## Truncation

Long sequences are cut into windows: gradients flow back a fixed number of steps while the hidden state carries forward. It saves memory, and the network cannot learn links longer than the window from gradients alone.

## Remedies

[[Gradient Clipping]] handles explosion. Vanishing needs a different cell: [[Long Short-Term Memory]].

## Practise

<details><summary>Why is this worse than in an ordinary deep network?</summary>
The same matrix is multiplied repeatedly, so its large or small directions compound.
</details>

## Key terms

* **Truncated BPTT:** backpropagating only a limited number of steps.
