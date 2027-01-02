In a **spiking** network, neurons stay silent until their voltage crosses a threshold, then send an instantaneous pulse. Information lives in **when** pulses happen.

**You need:** [[The Biological Neuron]].

## What is different

An ordinary unit receives numbers and outputs a number at once. A spiking unit lives in time: it remembers recent input as a voltage that fades, and its only message is that it has just fired.

## Leaky integrate-and-fire

$$\tau \frac{dv}{dt} = -(v - v_{\text{rest}}) + R\,I(t)$$

When v reaches the threshold, emit a spike and reset.

```bench
id: lif-spike
title: Drive a neuron
fallback: Change the input current and leak and watch the voltage build and fire.
```

## A neuron that detects coincidences

```python
def run(input_times, weight=0.6, tau=10.0, threshold=1.0, T=60):
    v, out = 0.0, []
    for t in range(T):
        v *= 1 - 1 / tau                       # leak
        v += weight * input_times.count(t)     # each incoming spike nudges the voltage
        if v >= threshold:
            out.append(t)
            v = 0.0
    return out

print("two spikes far apart:  ", run([10, 40]))
print("two spikes together:   ", run([10, 10]))
print("two spikes 3 ms apart: ", run([10, 13]))
print("two spikes 8 ms apart: ", run([10, 18]))
```

```output
two spikes far apart:   []
two spikes together:    [10]
two spikes 3 ms apart:  [13]
two spikes 8 ms apart:  []
```

The leak makes the neuron sensitive to timing: inputs count together only if they arrive close enough.

## Reading the four cases

Two spikes together fire the neuron at step 10. Three milliseconds apart it still fires, later, at 13. Eight apart, the first has leaked away before the second arrives, and nothing happens. So this single unit computes "did these arrive at about the same time?".

## Training them

A spike is a step function, with zero gradient almost everywhere. Three routes:

* local timing rules ([[Spike-Timing-Dependent Plasticity]]),
* convert a trained ordinary network into a spiking one,
* **surrogate gradients**: keep the spike in the forward pass and pretend it is smooth in the backward pass ([Neftci and others, 2019](https://arxiv.org/abs/1901.09948)).

Spiking networks usually trail ordinary ones in accuracy. Their attraction is energy use on suitable hardware.

## Why they are hard to train

A spike either happens or it does not. That step has a derivative of zero everywhere and no derivative at the threshold, so backpropagation has nothing to work with. The common answer is a **surrogate gradient**: use the real, all-or-nothing spike on the way forward, and pretend, on the way back, that the neuron had a smooth S-shaped response. It works well enough, and the gradients are by construction not the true ones.

Two more obstacles. The state carries over in time, so training means backpropagating through many time steps, with the cost and the instability that brings ([[Backpropagation Through Time]]). And the promised advantage is in **energy on the right hardware**; simulated on an ordinary chip, a spiking network is usually slower than the dense network it replaces, which is why progress is tied to the availability of [[Neuromorphic Hardware]].

## Practise

<details><summary>Why does the leak matter for coincidence detection?</summary>
Without it, any two inputs would add up, however far apart.
</details>

## Key terms

* **Spike:** an all-or-none event at a point in time.
