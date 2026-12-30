Take a recurrent network with **random, fixed** connections and train only a linear readout. The reservoir keeps a rich echo of the recent past; the readout picks out what is needed.

**You need:** [[Radial Basis Function Networks]] and [[Recurrent Neural Networks]].

![An input drives a fixed random recurrent network; only the connections to the output are trained.](_figures/reservoir.svg)

## The pond picture

Throw stones into a pond. The ripples at any moment carry traces of the last few stones, mixed together. You do not control the water; you only learn how to read the ripples.

## Echo state networks

$$h_t = \tanh(W h_{t-1} + W_{\text{in}} x_t), \qquad y_t = w \cdot h_t$$

Only w is learned, by least squares. W is scaled so that old inputs fade.

## Can it remember and combine?

The task: output x(t−1) × x(t−2), which needs memory **and** a non-linear combination.

```python
import numpy as np
rng = np.random.default_rng(0)
u = rng.uniform(-1, 1, 3000)
target = np.r_[0, 0, u[1:-1] * u[:-2]]

N = 100
W = rng.normal(0, 1, (N, N))
W *= 0.8 / np.abs(np.linalg.eigvals(W)).max()          # spectral radius below 1
win = rng.uniform(-1, 1, N)
def run(bias):
    h, H = np.zeros(N), []
    for x in u:
        h = np.tanh(W @ h + win * x + bias)
        H.append(h)
    return np.array(H)

def error(features):
    A = np.c_[features, np.ones(len(u))]
    w = np.linalg.lstsq(A[100:2000], target[100:2000], rcond=None)[0]
    return np.mean((A[2000:] @ w - target[2000:]) ** 2) / np.var(target)

print(f"current input only:        {error(u[:, None]):.3f}")
print(f"reservoir without biases:  {error(run(0)):.3f}")
print(f"reservoir with biases:     {error(run(rng.uniform(-1, 1, N))):.3f}")
```

```output
current input only:        0.949
reservoir without biases:  0.994
reservoir with biases:     0.008
```

The error is relative to always guessing the mean (1.0). Without biases, `tanh` units are odd functions: flipping every input flips every state, so a readout can never produce a product such as this, which does not flip. One random bias per unit fixes it. Training was still a single linear solve.

```bench
id: reservoir-xor
title: A random reservoir
fallback: Change the reservoir's strength and see how well the readout recovers a delayed combination.
```

## Why the scaling of W matters

If the recurrent weights are too large, ripples grow and drown the input in the network's own noise. If too small, they die at once and nothing is remembered. Useful reservoirs sit where past inputs fade gradually.

## Liquid state machines

The same idea with spiking neurons ([Maass and others, 2002](https://doi.org/10.1162/089976602760407955)); echo state networks are due to Jaeger (2001). Reservoirs can even be physical: a circuit or a material, with only the readout in software.

## Practise

<details><summary>Why keep the spectral radius below about one?</summary>
So the influence of old inputs dies away instead of building up.
</details>

## Key terms

* **Readout:** the trained output layer.
