A spike is always the same size, so a number has to be carried by **how many** spikes there are or by **when** they come.

**You need:** [[Spiking Neural Networks]].

## Two ways to say a number

You can tap quickly or slowly, or you can tap once and let the moment carry the meaning. The first is robust but slow to read; the second quick but sensitive to jitter.

## Two codes

* **Rate code:** a larger value gives more spikes in a time window.
* **Temporal code:** the timing itself carries the value, for example a stronger input spikes **earlier**.

## How fast can each be read?

```python
import numpy as np
rng = np.random.default_rng(0)
value = 0.3                                    # to be communicated, between 0 and 1

for window in (10, 100, 1000):
    rate = rng.random((2000, window)) < value * 0.2            # random spikes, up to 200 per second
    estimate = rate.mean(1) / 0.2
    print(f"rate code, {window:4} ms window: error {np.abs(estimate - value).mean():.3f}, about {rate.sum(1).mean():5.1f} spikes")

first_spike_ms = round((1 - value) * 20)       # latency code: stronger means sooner
print(f"latency code: one spike at {first_spike_ms} ms, decoded {1 - first_spike_ms / 20:.2f}")
```

```output
rate code,   10 ms window: error 0.325, about   0.6 spikes
rate code,  100 ms window: error 0.091, about   6.0 spikes
rate code, 1000 ms window: error 0.030, about  59.9 spikes
latency code: one spike at 14 ms, decoded 0.30
```

A random rate code needs a long window, and many spikes, to be precise. A timing code says the same with one spike, but any jitter in timing becomes error.

## In the brain

Both appear: firing rates track stimulus strength in many sensory neurons, while some auditory and visual processing depends on millisecond timing. Which code dominates where is still studied.

## How much of this is settled

Less than the neat division suggests. Both codes are present in real brains, and which one a particular circuit relies on is an **interpretation** of recordings, not something read off directly. An experimenter who averages over 100 ms will find rate codes; one who looks at millisecond precision will find timing. Neither measurement rules the other out.

What is not in doubt is the constraint that started the argument: some decisions are made faster than a rate code could deliver. That is a fact about speed, and it leaves open how the brain actually does it.

## Practise

<details><summary>Why is a rate code robust?</summary>
One missing or extra spike changes the count only slightly.
</details>

## Key terms

* **Latency code:** information in the time of the first spike.
