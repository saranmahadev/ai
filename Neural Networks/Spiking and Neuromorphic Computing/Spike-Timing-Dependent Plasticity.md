**STDP** changes a synapse according to which side fired first: input before output strengthens it, input after output weakens it.

**You need:** [[Hebbian Learning]] and [[Rate and Temporal Coding]].

## A hint of cause

If an input fired just **before** the output, it may have helped cause it, and is rewarded. If it fired just after, it cannot have, and is weakened. Timing stands in for a teacher.

## The window

$$\Delta w = \begin{cases} A_+ e^{-\Delta t/\tau} & \Delta t > 0 \\ -A_- e^{\Delta t/\tau} & \Delta t < 0 \end{cases}$$

where Δt = (time of output spike) − (time of input spike). Unlike Hebb's rule it has a **direction**: it favours inputs that help cause the output. [Bi and Poo (1998)](https://doi.org/10.1523/JNEUROSCI.18-24-10464.1998) measured such a window.

```bench
id: stdp-window
title: Before or after
fallback: Change the delay between two spikes and see whether the connection strengthens or weakens.
```

## Reading the averages

The ten inputs that fire together before the output end at weight 1.00, the ceiling; the ninety random ones at 0.43. The neuron has picked out the repeated pattern without any label, simply because those spikes reliably came first.

## What it learns

A neuron with 100 inputs. Ten of them fire together just before it does; the rest fire at random.

```python
import numpy as np
rng = np.random.default_rng(0)
w = np.full(100, 0.5)
pattern = np.arange(10)

for trial in range(300):
    times = rng.uniform(0, 100, 100)                # random input spike times in a 100 ms trial
    times[pattern] = 40 + rng.normal(0, 1, 10)      # the pattern, around 40 ms
    out = 45.0                                      # the neuron fires just after it
    dt = out - times
    w += np.where(dt > 0, 0.01 * np.exp(-dt / 10), -0.012 * np.exp(dt / 10))
    w = np.clip(w, 0, 1)

print(f"average weight of the 10 pattern inputs: {w[pattern].mean():.2f}")
print(f"average weight of the 90 random inputs:  {w[10:].mean():.2f}")
```

```output
average weight of the 10 pattern inputs: 1.00
average weight of the 90 random inputs:  0.43
```

The inputs that reliably came just before the output were strengthened; the rest drifted down.

## Practise

<details><summary>Why make depression slightly stronger than potentiation here?</summary>
So that uncorrelated inputs weaken on average instead of growing.
</details>

## Key terms

* **Potentiation / depression:** strengthening / weakening of a synapse.
