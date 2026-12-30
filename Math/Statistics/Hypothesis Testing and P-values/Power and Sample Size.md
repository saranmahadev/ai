**Power** is the chance that a study detects an effect of a given size. Work it out before collecting data, or you may run an experiment that could never have answered the question.

**You need:** [[Hypothesis Testing and P-values]].

## Four linked quantities

Effect size, sample size, threshold α and power. Fix three and the fourth follows.

## The planning formula

For comparing two proportions near p, with a two-sided α = 0.05 and 80% power, each group needs about

$$n \approx \frac{2\,(1.96 + 0.84)^2\, p(1-p)}{\delta^2}$$

where δ is the smallest difference worth detecting.

```python
def per_group(p, delta): return 2 * (1.96 + 0.84) ** 2 * p * (1 - p) / delta ** 2

for delta in (0.10, 0.05, 0.01):
    print(delta, round(per_group(0.65, delta)))
```

```output
0.1 357
0.05 1427
0.01 35672
```

Halving the difference quadruples the data.

## By simulation

```python
import numpy as np
rng = np.random.default_rng(0)

def power(n, p0=0.625, p1=0.675, trials=20_000):
    a, b = rng.binomial(n, p0, trials) / n, rng.binomial(n, p1, trials) / n
    pool = (a + b) / 2
    z = (b - a) / np.sqrt(2 * pool * (1 - pool) / n)
    return round(float(np.mean(np.abs(z) > 1.96)), 3)

for n in (200, 800, 1430):
    print(n, power(n))
```

```output
200 0.185
800 0.555
1430 0.804
```

With 200 per group, a real 5-point gain is usually missed. Our 400 tickets could not have settled the question.

## A torch in a dark room

A weak torch misses small objects, and failing to see one does not show it is absent. Sample size is the brightness, and it must be chosen for the smallest thing you care about.

## The winner's curse

In underpowered studies, the results that do reach significance overstate the effect.

```python
a, b = rng.binomial(200, 0.625, 100_000) / 200, rng.binomial(200, 0.675, 100_000) / 200
pool = (a + b) / 2
significant = (b - a) / np.sqrt(2 * pool * (1 - pool) / 200) > 1.96
print(round(float((b - a)[significant].mean()), 3), "against a true 0.05")
```

```output
0.119 against a true 0.05
```

## Practise

<details><summary>How can power be raised without more subjects?</summary>
Reduce noise: paired designs, better measurements, adjusting for difficulty.
</details>

## Key terms

* **Power:** probability of detecting a given real effect.
* **Minimum detectable effect:** the smallest effect a design is likely to find.
