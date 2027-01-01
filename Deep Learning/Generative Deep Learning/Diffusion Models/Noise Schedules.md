A **noise schedule** decides how much noise each step adds. It is a handful of numbers chosen before training, and a poor choice spoils a model that is otherwise correct.

**You need:** [[Adding Noise Step by Step]] and [[Learning to Remove Noise]].

## What it has to do

* **Start gently,** so that the last steps of generation only polish fine detail.
* **End in pure noise,** because that is what generation will be given to start from.
* **Spend time in the middle,** where the shape of the picture is decided.

## Ending too early

The second demand is the easiest to miss. Take the same 100 steps with two settings for the largest step:

```python
import numpy as np
for top in (0.1, 0.02):
    left = np.cumprod(1 - np.linspace(1e-4, top, 100))[-1]
    print(f"noise per step rising to {top}: signal left at the end {np.sqrt(left):.2f}")
```

```output
noise per step rising to 0.1: signal left at the end 0.07
noise per step rising to 0.02: signal left at the end 0.60
```

With the gentler one, the "noisiest" training example still contains 60% of the original. The network never once sees pure noise, and then generation hands it pure noise. It was not trained for that, and the samples suffer.

The number of steps and the size of the steps must be chosen **together**. A top value of 0.02 is a good choice over 1,000 steps and a bad one over 100.

## Nearly noise is not noise

The same fault in miniature went unnoticed in a famous model. Stable Diffusion's first versions used 1,000 steps with these values:

```python
beta = np.linspace(0.00085 ** 0.5, 0.012 ** 0.5, 1000) ** 2
print(f"signal left at the last step: {np.sqrt(np.cumprod(1 - beta)[-1]):.3f}")
```

```output
signal left at the last step: 0.068
```

Under 7% is left, which sounds harmless. But what survives longest is the picture's simplest feature, its overall brightness. During training the network could always read the brightness off the "noise", so it learned to trust it. Starting from real noise, whose average is middling, it produced pictures of middling brightness: asked for a very dark or very bright scene, it struggled. Lin and others ([2023](https://arxiv.org/abs/2305.08891)) traced the fault to the schedule and fixed it by making the last step exactly noise.

## Where the steps are spent

The original **linear** schedule raises β in a straight line. The **cosine** schedule ([Nichol and Dhariwal, 2021](https://arxiv.org/abs/2102.09672)) instead chooses how much signal should remain at each moment, and works out β from that.

```python
T = 1000
linear = np.cumprod(1 - np.linspace(1e-4, 0.02, T))
u = (np.arange(1, T + 1) / T + 0.008) / 1.008
cosine = np.cos(u * np.pi / 2) ** 2 / np.cos(0.008 / 1.008 * np.pi / 2) ** 2
print("share of time passed:    " + "".join(f"{s:>6.0%}" for s in (0.25, 0.5, 0.75, 0.9)))
for name, a in (("linear", linear), ("cosine", cosine)):
    print(f"{name} signal remaining:" + "".join(f"{np.sqrt(a[int(s * T) - 1]):6.2f}" for s in (0.25, 0.5, 0.75, 0.9)))
```

```output
share of time passed:       25%   50%   75%   90%
linear signal remaining:  0.72  0.28  0.06  0.02
cosine signal remaining:  0.92  0.70  0.38  0.16
```

The linear schedule has destroyed almost everything by three quarters of the way, so its last quarter trains the network on inputs that are all but pure noise. The cosine one fades evenly and gives the middle levels their share of the work.

## Bigger pictures need more noise

Neighbouring pixels in a large image are nearly equal, so averaging a few of them cancels noise and reveals the picture. The same noise level therefore hides **less** of a large image than of a small one. A schedule tuned at 64 × 64 is too gentle at 1024 × 1024, and large-image models shift theirs towards more noise.

## Choosing

Start from the schedule published with the model you are building on. If you change the image size, the number of steps or the kind of data, print the signal left at the end and at the middle, as above. It costs one line and catches the worst mistakes before training starts.

## Practise

<details><summary>You cut the training steps from 1,000 to 250 and keep β rising to 0.02. What breaks?</summary>
Far too much signal remains at the last step, so the network never learns to start from pure noise. Raise β roughly four times to compensate.
</details>

<details><summary>Why did slightly too much leftover signal show up as a brightness problem?</summary>
The average of a whole picture survives noise best, since averaging over many pixels cancels the noise. It was the last thing still readable.
</details>

## Key terms

* **Noise schedule:** the amount of noise added at each step.
* **Signal-to-noise ratio:** how strong the remaining data is compared with the noise.
