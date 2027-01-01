The ruler must reach the largest value. So one extreme number, out of thousands, can make every other number less accurate.

**You need:** [[Quantization]].

## One value ruins it for the rest

```python
import numpy as np
rng = np.random.default_rng(0)
x = rng.normal(0, 1, 1000)
for name, data in (("no outlier", x), ("one value of 100", np.append(x, 100.0))):
    s = np.abs(data).max() / 127
    err = np.abs(x - np.round(x / s) * s).mean()
    print(f"{name:17} scale {s:.3f}   average error of the ordinary values {err:.3f}")
```

```output
no outlier        scale 0.031   average error of the ordinary values 0.008
one value of 100  scale 0.787   average error of the ordinary values 0.200
```

Adding a single value of 100 stretches the marks 25 times further apart, and the other thousand values become 25 times less accurate. Nothing about them changed.

It is like photographing a room with the sun in the window. The camera adjusts to the sun, and the room goes black.

## Three ways out

**Smaller groups.** Do not use one ruler for a whole layer. Give each row or channel its own, so that an outlier hurts only its own group. This costs a few extra numbers and is almost always worth it.

**Clipping.** Choose a range that is too short on purpose, and let the rare extremes be cut off at the end.

```python
r = np.random.default_rng(1)
x = np.append(r.normal(0, 1, 10000), [40.0, -35.0])
for limit in (40.0, 8.0, 3.0, 1.0):
    s = limit / 127
    back = np.clip(np.round(x / s), -127, 127) * s
    print(f"clip at {limit:4}: typical error of ordinary values {np.abs(x - back)[:-2].mean():.4f}, "
          f"error on the largest outlier {abs(x[-2] - back[-2]):5.1f}")
```

```output
clip at 40.0: typical error of ordinary values 0.0773, error on the largest outlier   0.0
clip at  8.0: typical error of ordinary values 0.0157, error on the largest outlier  32.0
clip at  3.0: typical error of ordinary values 0.0069, error on the largest outlier  37.0
clip at  1.0: typical error of ordinary values 0.1655, error on the largest outlier  39.0
```

There is a best place in the middle. At 40 nothing is cut and everything is coarse. At 3 the ordinary values are most accurate. At 1 many ordinary values are beyond the limit and get cut too, and the error shoots up.

**Keep the outliers apart.** Store the few extreme values at full precision, and quantize the rest.

## Which one depends on what the outliers mean

Clipping at 3 turned a value of 40 into 3. If 40 was a fluke, that is a good trade. In large language models it often is not. A few of their activations are hundreds of times larger than the rest, always in the same places, and the model depends on them. Clip those and it starts producing nonsense.

The methods used for language models are largely different answers to this one problem:

| Method | What it does |
| --- | --- |
| [LLM.int8()](https://arxiv.org/abs/2208.07339) (2022) | keeps the outlier columns in 16 bits, the rest in 8 |
| [GPTQ](https://arxiv.org/abs/2210.17323) (2022) | rounds weights one column at a time and adjusts the remaining ones to make up for the error |
| [AWQ](https://arxiv.org/abs/2306.00978) (2023) | protects the weights that large activations will multiply |

## Practise

<details><summary>Why does one scale per channel help more than one extra bit sometimes does?</summary>
An extra bit halves the spacing. If one channel holds an outlier 25 times larger than the others, separating it shrinks their spacing 25 times.
</details>

<details><summary>You clip at the 99.9th percentile and the average error falls, yet the model gets worse. How?</summary>
The average counts every value equally. The few clipped ones may matter far more to the output than the many that improved.
</details>

## Key terms

* **Clipping:** cutting values that fall outside a chosen range down to its edge.
* **Per-channel quantization:** a separate scale for each row or channel.
