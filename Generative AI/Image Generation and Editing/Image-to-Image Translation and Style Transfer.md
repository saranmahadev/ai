Start from an existing image and change it: a sketch into a photo, summer into winter, a photo into a painting.

**You need:** [[Inpainting and Outpainting]].

## The dial

Noise destroys fine detail first and overall layout last. Adding a little lets the model rewrite texture while keeping composition; adding a lot lets it redraw almost everything.

## Add noise, then denoise

**SDEdit** noises the input part of the way and lets the model clean it up ([Meng and others, 2021](https://arxiv.org/abs/2108.01073)). The amount of noise is the **strength**:

```python
import numpy as np
# "Real images" are 2D points lying near the line y = x.
CENTRES = np.array([[t, t] for t in (-2.0, -1.0, 0.0, 1.0, 2.0)])

def score(x, sigma, spread=0.2):
    d = CENTRES[None] - x[:, None]
    var = spread ** 2 + sigma ** 2
    w = -(d ** 2).sum(2) / (2 * var)
    w = np.exp(w - w.max(1, keepdims=True))
    w /= w.sum(1, keepdims=True)
    return (w[..., None] * d).sum(1) / var

def distance_to_data(x):
    return np.abs(x[:, 0] - x[:, 1]) / np.sqrt(2)

def edit(point, strength, n=2000):
    rng = np.random.default_rng(0)
    sigmas = np.geomspace(strength, 0.02, 100)
    x = point + strength * rng.normal(size=(n, 2))
    for now, after in zip(sigmas[:-1], sigmas[1:]):
        x = x + (now - after) * now * score(x, now)
    return x

sketch = np.array([1.5, -0.5])                        # far from the data
for strength in (0.1, 0.5, 1.0, 3.0):
    out = edit(sketch, strength)
    print(f"strength {strength}: off the data by {distance_to_data(out).mean():.2f}, moved from the input by {np.linalg.norm(out - sketch, axis=1).mean():.2f}")
```

```output
strength 0.1: off the data by 1.27, moved from the input by 0.21
strength 0.5: off the data by 0.52, moved from the input by 1.06
strength 1.0: off the data by 0.29, moved from the input by 1.47
strength 3.0: off the data by 0.18, moved from the input by 2.12
```

Low strength keeps the input but leaves it unrealistic; high strength makes it realistic and forgets the input.

## Reading the strengths

At 0.1 the result stays close to the input (moved 0.21) and far from realistic data (off by 1.27). At 3.0 it is realistic (0.18) and far from the input (2.12). No setting wins on both, so the strength is chosen per task.

## Style as statistics

The older neural style transfer matched **which features occur together**, ignoring where ([Gatys and others, 2015](https://arxiv.org/abs/1508.06576)):

```python
rng = np.random.default_rng(1)
features = rng.normal(size=(100, 3))                  # 100 positions, 3 feature channels
gram = lambda f: f.T @ f / len(f)
print("same style after shuffling positions:", np.allclose(gram(features), gram(features[rng.permutation(100)])))
```

```output
same style after shuffling positions: True
```

## Practise

<details><summary>Which setting would you raise if the result ignores your sketch?</summary>
Lower the strength, or add structural conditioning such as ControlNet.
</details>

## Key terms

* **Strength:** how much noise is added before regenerating.
