A GAN is a game, not a minimisation: each side's loss moves as the other learns. That brings failures ordinary training does not have.

**You need:** [[Generative Adversarial Networks]] and [[Vanishing and Exploding Gradients]].

## The failures

* **Mode collapse:** the generator produces only some kinds of output.
* **Oscillation:** the two chase each other without settling.
* **Vanishing generator gradient:** a confident discriminator teaches nothing.

## The gradient problem, measured

The generator's signal through the discriminator's score a, for the two losses:

```python
import numpy as np
sig = lambda a: 1 / (1 + np.exp(-a))
for a in (-8, -2, 0, 2):
    d = sig(a)
    print(f"D(fake)={d:.4f}:  minimise ln(1-D): {d:.4f}   maximise ln D: {1 - d:.4f}")
```

```output
D(fake)=0.0003:  minimise ln(1-D): 0.0003   maximise ln D: 0.9997
D(fake)=0.1192:  minimise ln(1-D): 0.1192   maximise ln D: 0.8808
D(fake)=0.5000:  minimise ln(1-D): 0.5000   maximise ln D: 0.5000
D(fake)=0.8808:  minimise ln(1-D): 0.8808   maximise ln D: 0.1192
```

When fakes are obvious (D near 0), the original loss gives almost no gradient. The swapped loss gives nearly full strength.

## Why games can circle

The simplest game, min over x and max over y of xy, has its solution at (0, 0):

```python
x, y = 1.0, 1.0
for step in range(1, 201):
    x, y = x - 0.1 * y, y + 0.1 * x
    if step in (1, 50, 100, 200):
        print(f"step {step:3}: distance from the solution {np.hypot(x, y):.2f}")
```

```output
step   1: distance from the solution 1.42
step  50: distance from the solution 1.81
step 100: distance from the solution 2.33
step 200: distance from the solution 3.83
```

Simultaneous gradient steps spiral **outwards**.

## Remedies

| Remedy | Idea |
| --- | --- |
| [Wasserstein GAN](https://arxiv.org/abs/1701.07875) | a distance that gives gradients even when distributions do not overlap |
| [gradient penalty](https://arxiv.org/abs/1704.00028), [spectral normalisation](https://arxiv.org/abs/1802.05957) | keep the discriminator smooth |
| two learning rates, more discriminator steps | balance the players |
| average the generator's weights | damp oscillation |

## Watching progress

The losses do not show quality. Look at samples, and measure coverage and fidelity separately ([[Generative AI]]).

## Practise

<details><summary>Why is a perfect discriminator bad for training?</summary>
The original generator loss then has almost no gradient.
</details>

## Key terms

* **Mode collapse:** loss of variety in generated samples.
