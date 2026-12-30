Training and serving use electricity and water. Estimates are possible if the assumptions are stated.

**You need:** [[Building a Generative Product]].

## The chain of multiplication

Energy is chips × power each × hours × data-centre overhead. Emissions are energy × the carbon intensity of the grid. Each factor can be checked and changed separately, and a figure quoted without them cannot be.

## From chips to carbon

```python
def footprint(gpus, hours, watts=700, overhead=1.2, grams_per_kwh=400):
    kwh = gpus * hours * watts / 1000 * overhead
    return kwh / 1000, kwh * grams_per_kwh / 1e6          # MWh, tonnes of CO2

for name, gpus, hours in (("fine-tune", 4, 10), ("large training run", 10_000, 24 * 90)):
    mwh, tonnes = footprint(gpus, hours)
    print(f"{name:19} {mwh:10,.2f} MWh  {tonnes:8,.2f} t CO2")
```

```output
fine-tune                 0.03 MWh      0.01 t CO2
large training run   18,144.00 MWh  7,257.60 t CO2
```

Every input here is an assumption: power draw, data-centre overhead and especially the grid, which varies several-fold between places.

```bench
id: compute-carbon-cost
title: Estimate a run
fallback: Change hardware, hours and grid intensity and see energy and emissions.
```

## Reading the two rows

The large run is about 600,000 times the fine-tune. Per person, adapting an existing model is cheap; training from scratch is not. Both figures would change several-fold with a different grid.

## Serving can dominate

A model trained once may answer billions of requests. Energy per answer is small but varies widely with model size, output length and batching; image and especially video generation cost far more than short text.

## What helps

Smaller models where they suffice, caching, quantization, batching, and cleaner locations. See [Patterson and others, 2021](https://arxiv.org/abs/2104.10350).

## Practise

<details><summary>Why are published footprints hard to compare?</summary>
They include different things (training only, failed runs, hardware manufacture) and assume different grids.
</details>

## Key terms

* **PUE:** total data-centre energy divided by the computing equipment's.
