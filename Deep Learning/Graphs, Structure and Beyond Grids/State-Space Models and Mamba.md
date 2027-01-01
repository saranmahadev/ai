Attention compares every position with every other, so cost grows with the square of the length. A **state-space model** reads the sequence once, keeping a fixed-size state, so cost grows linearly.

**You need:** [[Recurrent Neural Networks]] and [[Self-Attention from Scratch]].

## Why linear matters

In an ordinary RNN each state passes through a non-linearity, so step 100 cannot be computed before step 99. Without it, the state is a fixed weighted sum of past inputs, and weighted sums can be computed all at once.

## A linear recurrence

$$h_t = a\,h_{t-1} + b\,x_t, \qquad y_t = c\,h_t$$

with vectors and matrices in real models. It is an RNN **without the non-linearity** in the state, and that makes a difference: unrolled, the output is a weighted sum of past inputs, so a whole sequence can be processed **in parallel** as a long convolution.

```python
import numpy as np
x = np.array([1.0, 0, 0, 2, 0, 0])
a = 0.5

h, step_by_step = 0.0, []
for xt in x:
    h = a * h + xt
    step_by_step.append(h)

kernel = a ** np.arange(len(x))
all_at_once = np.convolve(x, kernel)[:len(x)]
print("recurrence: ", np.round(step_by_step, 3))
print("convolution:", np.round(all_at_once, 3))
```

```output
recurrence:  [1.    0.5   0.25  2.125 1.062 0.531]
convolution: [1.    0.5   0.25  2.125 1.062 0.531]
```

[S4](https://arxiv.org/abs/2111.00396) (2021) showed how to choose the matrices so that such models remember over very long ranges.

## Selectivity

A fixed a forgets everything at the same rate. **[Mamba](https://arxiv.org/abs/2312.00752)** (2023) computes the recurrence's settings **from the current input**, so the model can decide what to keep and what to ignore.

![A fixed decay lets an early value fade; an input-dependent gate keeps it through unimportant inputs.](_figures/selective.svg)

A hand-set illustration: remember the value marked as important and ignore the noise after it.

```python
rng = np.random.default_rng(0)
values = rng.normal(0, 1, 50)
important = np.zeros(50, bool)
important[3] = True
values[3] = 5.0

fixed, selective = 0.0, 0.0
for v, flag in zip(values, important):
    fixed = 0.9 * fixed + 0.1 * v
    keep = 0.0 if flag else 1.0                  # in Mamba this is computed by the network
    selective = keep * selective + (1 - keep) * v
print(f"value to remember 5.00   fixed decay: {fixed:.2f}   selective: {selective:.2f}")
```

```output
value to remember 5.00   fixed decay: 0.73   selective: 5.00
```

Input-dependent settings rule out the simple convolution trick; Mamba uses a parallel **scan** instead.

## Reading the two numbers

The task is to keep 5.00 through a run of noise. A fixed decay must forget the value at the same rate as the noise, ending at 0.73. A gate that depends on the input can close during the noise and keep 5.00. Here the gate was set by hand; in Mamba it is learned.

## Compared with attention

| | Attention | State-space |
| --- | --- | --- |
| Cost with length n | grows as n² | grows as n |
| Memory while generating | grows with n | fixed |
| Exact recall of an earlier token | easy: it is still there | limited by the state size |

Because of the last row, many recent models are **hybrids**, mixing a few attention layers into mostly linear-time ones.

## Practise

<details><summary>Why can a fixed-size state not copy an arbitrarily long passage exactly?</summary>
A fixed number of values cannot hold unbounded information.
</details>

## Key terms

* **State:** the fixed-size summary of everything read so far.
* **Selective:** with input-dependent settings.
