A **gated** feed-forward layer computes two expansions and multiplies them: one proposes values, the other decides how much of each to let through.

**You need:** [[The Feed-Forward Sublayer]].

$$\mathrm{SwiGLU}(x) = W_2\big(\mathrm{swish}(W_g x) \odot W_1 x\big), \qquad \mathrm{swish}(z) = z\,\sigma(z)$$

**GeGLU** uses GELU for the gate instead.

```python
import numpy as np
z = np.array([-4.0, -1.0, 0.0, 1.0, 4.0])
sig = 1 / (1 + np.exp(-z))
print("relu :", np.maximum(z, 0))
print("swish:", np.round(z * sig, 3))
```

```output
relu : [0. 0. 0. 1. 4.]
swish: [-0.072 -0.269  0.     0.731  3.928]
```

## Keeping the size fair

Three matrices instead of two, so the hidden width is reduced to about ⅔ for the same parameter count:

```python
d = 4096
plain = 2 * d * (4 * d)
hidden = int(2 / 3 * 4 * d)
gated = 3 * d * hidden
print(f"plain, hidden {4 * d}: {plain / 1e6:.1f}M")
print(f"gated, hidden {hidden}: {gated / 1e6:.1f}M")
```

```output
plain, hidden 16384: 134.2M
gated, hidden 10922: 134.2M
```

[Shazeer (2020)](https://arxiv.org/abs/2002.05202) reported better quality at matched size; LLaMA, PaLM and many others adopted gated layers.

## Practise

<details><summary>Why shrink the hidden layer?</summary>
So the comparison is at equal parameters and compute.
</details>

## Key terms

* **Gate:** a multiplier computed from the input that controls what passes.
