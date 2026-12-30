A neuron is a cell that collects small electrical signals, adds them up over time, and sends a pulse of its own when the total is high enough. Artificial neurons keep a small part of that story.

**You need:** [[The Artificial Neuron and Activation Functions]].

![A neuron: dendrites collect signals, the cell body adds them, and the axon carries a pulse to synapses on other neurons.](_figures/neuron.svg)

## The parts

| Part | Role |
| --- | --- |
| **dendrites** | receive signals from other neurons |
| **cell body** | the voltage across its membrane sums them |
| **axon** | carries the outgoing pulse |
| **synapse** | the junction to the next cell, usually chemical |

A human brain has roughly 86 billion neurons ([Azevedo and others, 2009](https://doi.org/10.1002/cne.21974)), many with thousands of synapses.

## A leaky bucket

Picture a bucket with a hole. Each incoming signal pours in a little water, and the hole drains it. Only if water arrives fast enough does the level reach the rim, and then the bucket tips and starts again.

## The spike

The membrane rests near −70 mV. Inputs push it up or down, and it **leaks** back towards rest. If it passes a threshold (around −55 mV), an **action potential** fires: a brief pulse of the same size every time. Hodgkin and Huxley (1952) worked out the ion flows behind it.

So a neuron cannot say "more" with a bigger pulse. It says it with **timing** and **rate**.

## Simulate one

The simplest useful model, **leaky integrate-and-fire**:

```python
def simulate(current, ms=1000, dt=0.1):
    v, spikes = -70.0, 0
    for _ in range(int(ms / dt)):
        v += dt / 20 * (-(v + 70) + 10 * current)       # leak towards rest, pushed up by input
        if v >= -55:
            spikes, v = spikes + 1, -70.0               # fire and reset
    return spikes

for current in (1.0, 1.4, 1.6, 2.0, 3.0, 5.0):
    print(f"input {current:.1f}: {simulate(current):3d} spikes per second")
```

```output
input 1.0:   0 spikes per second
input 1.4:   0 spikes per second
input 1.6:  18 spikes per second
input 2.0:  36 spikes per second
input 3.0:  71 spikes per second
input 5.0: 138 spikes per second
```

Below a certain input nothing ever happens; above it the rate climbs. A [[The Artificial Neuron and Activation Functions|ReLU]] is a crude cartoon of this curve: zero, then rising.

## Reading the firing rates

At inputs 1.0 and 1.4 the neuron never fires: the leak drains charge as fast as it arrives. At 1.6 it fires 18 times a second and by 5.0, 138. The threshold, then rise, is the behaviour that a ReLU imitates with a single formula and no time.

## What the cartoon leaves out

Dendrites that compute on their own, dozens of chemical messengers, inhibitory and excitatory cell types, timing, and growth of new connections. "Neural network" names an inspiration, not a brain model. See [[Spiking Neural Networks]] for models that keep the spikes.

## Practise

<details><summary>Why does a weak, constant input never make this neuron fire?</summary>
The leak balances it: the voltage settles below threshold.
</details>

## Key terms

* **Action potential:** the all-or-none electrical pulse of a neuron.
* **Synapse:** the junction across which one neuron influences another.
