**Neuromorphic** chips build spiking neurons in hardware. They compute when spikes arrive and keep memory next to the computation, aiming for very low power.

**You need:** [[Spiking Neural Networks]] and [[Rate and Temporal Coding]].

## The two ideas

* **Event-driven:** no spike, no work.
* **Memory beside computation:** weights are stored by each neuron, avoiding the costly traffic between a processor and separate memory.

## Why memory placement matters

In ordinary chips, fetching a weight from memory can cost far more energy than multiplying by it. Keeping each weight next to the unit that uses it removes much of that traffic.

## When is event-driven cheaper?

A dense layer does every multiplication every step. An event-driven one does only those triggered by spikes, each costing more overhead. The figures are illustrative:

```python
inputs, outputs, steps = 1000, 1000, 20
dense = inputs * outputs                                   # one pass of an ordinary layer
for activity in (0.001, 0.01, 0.1, 0.5):
    events = inputs * activity * steps * outputs           # operations over 20 time steps
    print(f"{activity:6.1%} of inputs spiking per step: {events / dense:6.2f}× the operations of one dense pass")
```

```output
  0.1% of inputs spiking per step:   0.02× the operations of one dense pass
  1.0% of inputs spiking per step:   0.20× the operations of one dense pass
 10.0% of inputs spiking per step:   2.00× the operations of one dense pass
 50.0% of inputs spiking per step:  10.00× the operations of one dense pass
```

The advantage exists only when activity is **sparse**. With busy inputs and many time steps it disappears.

## Reading the ratios

Here each spike-driven operation is counted as costing 20 times a dense one in overhead. At 0.1% activity the event-driven design does 0.02 times the work, at 10% twice as much, at 50% ten times as much. Without sparsity the cleverness is a loss.

## Examples

IBM's [TrueNorth](https://doi.org/10.1126/science.1254642) (2014), Intel's [Loihi](https://doi.org/10.1109/MM.2018.112130359) (2018) and Manchester's SpiNNaker. They remain mostly research platforms. Event cameras, which report only changing pixels, are a natural partner.

## Practise

<details><summary>Name a task well suited to event-driven hardware.</summary>
Always-on sensing where little happens most of the time, such as detecting a sound or a movement.
</details>

## Key terms

* **Event-driven:** computing only when something changes.
