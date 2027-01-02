A weather forecast used to mean one thing: divide the air into boxes, apply the laws of physics, and compute for hours on one of the largest machines on Earth. Since 2023, networks running on a single chip have matched and beaten this on many measures, in about a minute. They were never told a single law.

**You need:** [[Graph Neural Networks]], [[Differential Equations]] and [[Forecasting with Networks]].

## One step, again and again

There's an enormous record: for every few hours since 1979, the best estimate of temperature, wind, pressure and moisture, everywhere on Earth and at many heights.

So the task is simple to state. In goes the state now (and six hours ago). Out comes the state six hours from now. To forecast ten days, feed the result back in, 40 times.

The Earth is a ball, and a square grid fits badly: at the poles the squares get thin. GraphCast lays a net of evenly spread points over it, and passes messages along short **and** long links, so that news can travel far in one step ([Lam and others, 2023](https://doi.org/10.1126/science.adi2336)).

## Small errors grow

The weather is **chaotic**. Two states that are almost alike drift apart. Here is the smallest chaotic rule there is, with two starts that differ by a millionth:

```python
import numpy as np
step = lambda x: 3.9 * x * (1 - x)
a, b = 0.400000, 0.400001
print("step   one       other     apart")
for t in range(1, 31):
    a, b = step(a), step(b)
    if t in (1, 5, 10, 20, 30):
        print(f"{t:3}  {a:.5f}   {b:.5f}   {abs(a - b):.5f}")
```

```output
step   one       other     apart
  1  0.93600   0.93600   0.00000
  5  0.57143   0.57141   0.00002
 10  0.12181   0.12167   0.00013
 20  0.89072   0.83142   0.05929
 30  0.76140   0.39236   0.36903
```

After some 25 steps they have nothing to do with each other. No better network can help against that. The measurements are never perfect, and so there's a limit, at about two weeks for single weather systems.

## Why the forecasts turn to mush

Train with squared errors, and there's a second problem. If a storm could go left or right, the best answer under squared error is **half a storm in each place**. Nobody will ever see such weather.

```python
rng = np.random.default_rng(0)
x = 0.4 + rng.normal(0, 1e-4, 5000)                          # 5000 slightly different starts
single = x[:5].copy()
print("step   average of all   spread   five single runs")
for t in range(1, 31):
    x = step(x); single = step(single)
    if t in (1, 10, 15, 30):
        print(f"{t:3} {x.mean():12.3f} {x.std():12.3f}      {single.round(2).tolist()}")
```

```output
step   average of all   spread   five single runs
  1        0.936        0.000      [0.94, 0.94, 0.94, 0.94, 0.94]
 10        0.124        0.014      [0.12, 0.12, 0.11, 0.12, 0.13]
 15        0.824        0.179      [0.91, 0.95, 0.76, 0.91, 0.97]
 30        0.595        0.301      [0.15, 0.12, 0.47, 0.94, 0.84]
```

The average settles at a calm value in the middle, and keeps to it. The single runs go on jumping about. A network that minimises squared error learns to say the **average**. Its maps grow smoother with every day, and its storms too weak. By the usual score it looks excellent.

## Many possible tomorrows

The way out is the one meteorologists have used for decades: don't give one forecast, but fifty. Each starts a little differently, and if 40 of them show rain, the chance of rain is 80%.

Networks can do that well. Train them to **draw** a possible next state, with a diffusion model, and not to give the average. Each draw is sharp, like real weather. GenCast makes 15-day forecasts like that, and did better than the leading physical system on most of the quantities tested ([Price and others, 2024](https://doi.org/10.1038/s41586-024-08252-9)).

## What stands on whose shoulders

* **The starting state still comes from physics.** Turning millions of readings from satellites and balloons into one consistent map is done with the classical models. Learning this as well is the current work.
* **The record was made with physics too.** The networks learned from the classical models' best estimates.
* **Rare extremes.** The worst storm in a century has been seen once, or never. Networks tend to make extremes too mild. Look at them separately.
* **A warmer climate.** They know the weather of 1979 until recently. For the climate in 2080, you need the laws.

Weather services now run both side by side.

## Practise

<details><summary>A network forecasts "1 mm of rain" for every day of the second week. What is going on?</summary>
It gives the average over what could happen. In truth there will be some dry days and some wet ones.
</details>

<details><summary>Why is a step of six hours better than one of ten minutes?</summary>
Fewer steps, so fewer chances for errors to pile up. And one of 24 hours would be harder to learn. It's a compromise.
</details>

## Key terms

* **Roll-out:** feeding a model's forecast back in to go further.
* **Chaos:** tiny differences at the start that grow until nothing is left of the forecast.
* **Ensemble forecast:** many possible futures, from which chances can be counted.
