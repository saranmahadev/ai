The forward half of a diffusion model destroys data on purpose, a little at a time. Nothing is learned here, but one piece of arithmetic in it is what makes training affordable.

**You need:** [[Diffusion Models]] and [[Variance and Standard Deviation]].

![A ring of eight blobs gradually dissolves into shapeless noise as noise is added.](_figures/diffusion.svg)

## One step

Take a data point x₀. At each step, shrink it slightly and add a little Gaussian noise ε:

$$x_t = \sqrt{1-\beta_t}\,x_{t-1} + \sqrt{\beta_t}\,\varepsilon$$

The number βₜ says how much noise step t adds, and is small, such as 0.01.

Why shrink at all? If you only added noise, the values would spread further and further. Shrinking by √(1 − β) removes exactly as much variance as the noise puts in: data with variance 1 has variance (1 − β) after shrinking, and adding β brings it back to 1. Every noise level therefore has the same overall scale, which is what a network likes to be fed.

## All the steps at once

Training needs examples at random noise levels. Reaching step 50 by taking 50 steps, for every example, would be slow. It is not needed.

Two steps in a row shrink twice, and the shrinkings multiply. They also add two independent Gaussian noises, and independent Gaussians add up to another Gaussian whose **variance** is the sum. So two steps are the same as one larger step, and so are fifty. With ᾱₜ for the product of all the (1 − β) up to t:

$$x_t = \sqrt{\bar\alpha_t}\,x_0 + \sqrt{1-\bar\alpha_t}\,\varepsilon$$

The first factor is how much **signal** is left and the second how much **noise** there is. Check it by doing both, on 200,000 copies of the single value 2:

```python
import numpy as np
rng = np.random.default_rng(0)
T = 100
beta = np.linspace(1e-4, 0.1, T)            # noise added at each step
alpha_bar = np.cumprod(1 - beta)            # product so far

x = np.full(200_000, 2.0)
for t in range(50):                         # fifty small steps
    x = np.sqrt(1 - beta[t]) * x + np.sqrt(beta[t]) * rng.normal(size=x.size)

jump = np.sqrt(alpha_bar[49]) * 2.0 + np.sqrt(1 - alpha_bar[49]) * rng.normal(size=x.size)
print(f"fifty steps: mean {x.mean():.2f}, spread {x.std():.2f}")
print(f"one jump:    mean {jump.mean():.2f}, spread {jump.std():.2f}")
```

```output
fifty steps: mean 1.06, spread 0.85
one jump:    mean 1.06, spread 0.85
```

The same distribution, for one line of arithmetic instead of fifty.

## Watching the signal fade

```python
for t in (0, 25, 50, 75, 99):
    print(f"t={t:2}: signal {np.sqrt(alpha_bar[t]):.2f}   noise {np.sqrt(1 - alpha_bar[t]):.2f}")
```

```output
t= 0: signal 1.00   noise 0.01
t=25: signal 0.85   noise 0.53
t=50: signal 0.52   noise 0.86
t=75: signal 0.23   noise 0.97
t=99: signal 0.07   noise 1.00
```

Signal and noise are not two halves of a whole: their **squares** add up to 1. At t = 50 the noise already outweighs the signal. By the last step only 7% of the original value is left, and whatever you started with, the result looks like plain Gaussian noise. That is essential, because generation will start from plain Gaussian noise.

```bench
id: diffusion-noise
title: Add noise step by step
fallback: Move through time and watch data turn into noise.
```

## Where the shortcut stops working

It depends on the noise being Gaussian and independent at every step. For data that is not made of continuous numbers, such as words, "add a little Gaussian noise" has no meaning, and another way of destroying the data has to be found.

## Practise

<details><summary>If βₜ = 0.02 at every step, how much signal is left after 100 steps?</summary>
ᾱ = 0.98¹⁰⁰ ≈ 0.13, and the signal factor is its square root, about 0.36. That is far from gone, so 100 such steps are too few.
</details>

<details><summary>Why does nothing in the forward process need training?</summary>
It is a fixed recipe: shrink, then add random noise. There is nothing to adjust to the data.
</details>

## Key terms

* **βₜ:** the share of variance that step t replaces with noise.
* **ᾱₜ:** the share of the original variance that survives t steps.
