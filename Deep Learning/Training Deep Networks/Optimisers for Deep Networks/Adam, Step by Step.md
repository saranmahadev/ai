Adam's first steps are all the same size, whatever the gradient. Following the arithmetic for two steps shows why, and explains both its strength and its odd habits.

**You need:** [[Optimisers for Deep Networks]].

## Two running averages

For each weight Adam keeps two notes:

* **m**, a running average of the gradient: *which way have we been going?*
* **v**, a running average of the gradient squared: *how large are gradients here, usually?*

and steps by roughly m / √v, times the learning rate.

```python
import numpy as np
g = np.array([1000.0, 1.0])              # the first gradient: one direction 1,000 times steeper
m, v = np.zeros(2), np.zeros(2)
for t in (1, 2):
    m = 0.9 * m + 0.1 * g
    v = 0.999 * v + 0.001 * g * g
    m_hat, v_hat = m / (1 - 0.9 ** t), v / (1 - 0.999 ** t)
    print(f"step {t}: m {np.round(m, 2)}  corrected {np.round(m_hat, 2)}  update {np.round(0.05 * m_hat / (np.sqrt(v_hat) + 1e-8), 4)}")
```

```output
step 1: m [100.    0.1]  corrected [1000.    1.]  update [0.05 0.05]
step 2: m [190.     0.19]  corrected [1000.    1.]  update [0.05 0.05]
```

## The correction

Look at m after the first step: 100, though the gradient was 1,000. The average started at zero, so at first it is mostly that zero. Dividing by 1 − 0.9ᵗ undoes exactly that. Early on the divisor is small (0.1 at step 1) and the correction large; after some fifty steps it is nearly 1 and disappears.

v starts at zero too, and much more stubbornly, since it changes by a thousandth per step. Uncorrected, it would be far too small, and dividing by its root would make the first steps several times too large.

## Where the step size comes from

One gradient was 1,000 and the other 1. Both weights moved by **0.05**, the learning rate. The size cancelled: 1000 / √(1000²) = 1.

So in Adam the learning rate means something concrete. It is about **how far each weight moves per step**. That is why the same rate, such as 0.0003, works across very different networks, and why Adam forgives a poorly scaled one.

## The price

```python
for size in (100.0, 1.0, 0.001):
    g = np.array([size])
    update = 0.05 * g / (np.sqrt(g * g) + 1e-8)          # the first Adam step, after correction
    print(f"gradient {size:>7}: SGD step {0.05 * size:<8.5g} Adam step {update[0]:.4f}")
```

```output
gradient   100.0: SGD step 5        Adam step 0.0500
gradient     1.0: SGD step 0.05     Adam step 0.0500
gradient   0.001: SGD step 5e-05    Adam step 0.0500
```

A gradient of 0.001 may be nothing but noise, and yet its first step is as large as for a gradient of 100. Two things keep this in check:

* When the sign keeps flipping, the average m shrinks towards zero while v does not, so **steps shrink when directions disagree**. That is the real signal Adam uses: consistency, not size.
* The small constant ε stops a gradient of almost exactly zero from being blown up to a full step.

Even so, near the bottom Adam tends to jitter by about one learning rate. Lowering the rate towards the end of training settles it ([[Learning Rate Schedules and Warmup]]).

## Where it goes wrong

**After a quiet spell.** If a weight has had tiny gradients for a long time, v is tiny. When a large gradient arrives, the step is measured against that quiet past and can be much larger than the learning rate. Rarely used word embeddings live like this. Gradient clipping limits the damage.

**When restarting.** Save m and v along with the weights. Without them a resumed run begins again with no memory, and the loss jumps.

Source: Kingma and Ba, [Adam](https://arxiv.org/abs/1412.6980) (2014).

## Practise

<details><summary>Every gradient is multiplied by 10 because you changed the units of the loss. What changes for SGD and for Adam?</summary>
SGD's steps become ten times larger. Adam's hardly change, since both m and √v grow by ten.
</details>

<details><summary>Gradients for a weight alternate between +1 and −1. What does Adam do?</summary>
m stays near 0 and v near 1, so the weight barely moves, which is right: there is no consistent direction.
</details>

## Key terms

* **Bias correction:** undoing the pull towards zero of an average that started at zero.
* **Adaptive learning rate:** a step size adjusted for each weight from its past gradients.
