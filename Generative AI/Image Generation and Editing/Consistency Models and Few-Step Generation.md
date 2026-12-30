A diffusion model builds a picture in many small steps, each one a full pass through a large network. A **consistency model** learns to jump from noise to the finished result in one step, or a few.

**You need:** [[Diffusion Sampling]] and [[Knowledge Distillation]].

## Why one step of an ordinary model fails

A diffusion denoiser answers: given this noisy input, what is the **average** clean data that could have produced it? From pure noise, almost anything could have, so the answer is the average of everything, which looks like nothing.

The smallest example makes this visible. The data are numbers close to −1 or +1. Noise of size σ is added, and the best denoiser can be written exactly.

```python
import numpy as np
S = 0.05                                             # spread of each of the two clusters

def denoise(x, sigma):                               # E[clean | noisy], exact for this data
    var = S**2 + sigma**2
    log_w = np.stack([-(x - m)**2 / (2 * var) for m in (-1, 1)])
    w = np.exp(log_w - log_w.max(0)); w /= w.sum(0)
    means = np.stack([m + (x - m) * S**2 / var for m in (-1, 1)])
    return (w * means).sum(0)

noise = np.random.default_rng(0).normal(0, 10, 2000)
print("one denoising step:", np.round(denoise(noise, 10)[:5], 2))
```

```output
one denoising step: [ 0.01 -0.01  0.06  0.01 -0.05]
```

Every output is near 0, between the two real values. In pictures, this is a grey blur.

## Many small steps follow a path

Sampling instead moves gradually, lowering σ a little at a time. Each starting noise traces a smooth path to one clean result.

```python
def sample(x, steps):
    sigmas = np.r_[10 * (np.linspace(1, 0, steps + 1)[:-1])**3, 0]
    for s, s_next in zip(sigmas[:-1], sigmas[1:]):
        x = x + (s_next - s) * (x - denoise(x, s)) / s
    return x

def quality(x):
    return (np.abs(np.abs(x) - 1) < 0.15).mean()     # share landing on a real value

for steps in (1, 2, 4, 8, 32):
    print(f"{steps:3} steps: {quality(sample(noise, steps)):4.0%} realistic")
```

```output
  1 steps:   0% realistic
  2 steps:  14% realistic
  4 steps:  97% realistic
  8 steps:  97% realistic
 32 steps:  99% realistic
```

Quality costs steps, and each step is a network call.

## Learn the end of the path

All points on one path lead to the same end. A consistency model is trained to output that end **from any point on the path**, so it gives consistent answers along it. One way to train it is **distillation**: run the slow sampler as a teacher and have a student learn noise → result.

![A curved path runs from noise to data. A diffusion sampler walks it in steps; a consistency model jumps from any point to its end.](_figures/consistency.svg)

```python
teacher_in = np.linspace(-30, 30, 601)
teacher_out = sample(teacher_in, 256)                # slow, done once, in advance

def one_step(x):
    return np.interp(x, teacher_in, teacher_out)     # the "student": here just a table

out = one_step(noise)
print(f"one step: {quality(out):.0%} realistic, {np.mean(out > 0):.0%} on the +1 side")
```

```output
one step: 99% realistic, 48% on the +1 side
```

## Reading the result

One call now does what needed many. The outputs land on the two real values, in roughly equal numbers, so variety is kept. The work did not vanish: it moved into training, where the teacher ran the slow sampler.

The table only maps the starting noise to the end, which is plain distillation; a consistency model also takes the noise level, so it can start anywhere on the path and be applied again for a few refining steps.

A real student is a neural network, and the published method does not need finished teacher samples for every input; it learns by making its answers at neighbouring points on a path agree ([Song and others, 2023](https://arxiv.org/abs/2303.01469)). [Latent consistency models](https://arxiv.org/abs/2310.04378) apply the idea inside the compressed space of [[Latent Diffusion]] and produce images in two to four steps.

## What you give up

* **Fine detail.** One step is usually somewhat worse than many. A few steps recovers much of it.
* **Control.** With fewer steps there are fewer places to steer with guidance, and very strong guidance behaves differently.
* **Another training run,** which must be repeated when the base model changes.

## Choosing

For live previews, interactive editing and large volumes, use a few-step model. For the best single image, when seconds do not matter, sample the original model with more steps. Also compare better samplers ([[Diffusion Sampling]]), which cost no training at all, and [[Flow Matching]], which aims for straighter paths.

## Practise

<details><summary>Why does a single step of the original model give a blur?</summary>
It predicts the average of all clean images consistent with the input, and from pure noise that is the average of everything.
</details>

<details><summary>Where did the computation go when sampling became one step?</summary>
Into training: the slow process was run in advance and its result was learned.
</details>

## Key terms

* **Consistency model:** a model trained to give the same final output from every point on one sampling path.
* **Distillation:** training a fast student model to reproduce what a slow teacher does.
