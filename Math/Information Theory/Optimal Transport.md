You have a pile of sand and want it in another place and another shape. What is the least work that will do it? The answer measures how far apart two **distributions** are, and it still makes sense where other measures give up.

**You need:** [[KL Divergence]] and [[Joint and Marginal Distributions]].

## When the usual measure goes blind

Three forecasts for the temperature tomorrow. It turns out to be exactly 20 degrees.

* A says 21, B says 30, and each is quite sure.

[[KL Divergence]] compares the probabilities at each value **separately**. Neither forecast gave any probability to 20, so both are infinitely wrong, and equally so. KL doesn't know that 21 is close to 20. It doesn't know that the values lie on a scale at all.

Moving sand knows. Shifting A's pile by 1 degree is little work. Shifting B's by 10 is ten times as much.

## Work = amount × distance

A **transport plan** says how much goes from each place to each other place. Its cost is the sum of amount times distance. The cheapest plan gives the **Wasserstein distance**, which is also called the earth mover's distance.

In the table it stands beside a tame relative of KL, the **Jensen–Shannon** divergence, which cannot become infinite.

In one dimension, the best plan is simple: keep the order. The leftmost grain goes to the leftmost place, and so on. With two equal sets of numbers, that means sorting both and comparing them pair by pair.

```python
import numpy as np
def wasserstein(a, b):
    return np.abs(np.sort(a) - np.sort(b)).mean()

def js(a, b, edges):
    """KL of each to their average: 0 for equal distributions, and never more than ln 2."""
    p, q = (np.histogram(x, edges)[0] / len(x) for x in (a, b))
    m = (p + q) / 2
    kl = lambda r: np.sum(r[r > 0] * np.log(r[r > 0] / m[r > 0]))
    return (kl(p) + kl(q)) / 2

rng = np.random.default_rng(0)
real = rng.normal(0, 1, 5000)
edges = np.arange(-40, 40, 0.5)
print("shift   Wasserstein   JS")
for shift in (0, 1, 3, 10, 20):
    fake = rng.normal(shift, 1, 5000)
    print(f"{shift:4} {wasserstein(real, fake):12.2f} {js(real, fake, edges):8.2f}")
```

```output
shift   Wasserstein   JS
   0         0.04     0.00
   1         1.01     0.11
   3         3.00     0.53
  10        10.01     0.69
  20        20.00     0.69
```

The Wasserstein distance grows steadily with the shift. The other reaches its highest value as soon as the two no longer overlap, and stays there. It can't tell a shift of 10 from a shift of 20. KL itself would be infinite for both.

## Why it matters for learning

A model that learns by going downhill needs a slope. Suppose it produces pictures that have nothing in common with the real ones yet, which is always so at the start. Then a measure of this kind is flat in every direction: no hint which way to go. The transport distance always says "a little closer" or "a little further".

This is the idea of the **Wasserstein GAN** ([Arjovsky and others, 2017](https://arxiv.org/abs/1701.07875)), which made a family of image generators easier to train.

## Who goes where

The plan itself is often more useful than its cost. Here three bakeries supply three cafés. Each route has a distance, and the amounts must add up on both sides.

```python
supply, demand = np.array([40, 30, 30.0]), np.array([50, 20, 30.0])
distance = np.array([[1, 4, 6], [3, 1, 5], [6, 4, 2.0]])

def transport(supply, demand, cost, softness=0.05, rounds=2000):
    """Sinkhorn's method: start from a soft preference for short routes, then fix rows and columns in turn."""
    K = np.exp(-cost / softness / cost.max())
    u = np.ones(len(supply))
    for _ in range(rounds):
        v = demand / (K.T @ u)
        u = supply / (K @ v)
    return u[:, None] * K * v

plan = transport(supply, demand, distance)
print(plan.round(0).astype(int))
print("cost:", round(float((plan * distance).sum()), 1), "  if everyone supplied everyone evenly:", round(float((np.outer(supply, demand) / 100 * distance).sum()), 1))
```

```output
[[40  0  0]
 [10 20  0]
 [ 0  0 30]]
cost: 150.0   if everyone supplied everyone evenly: 352.0
```

The second bakery splits its bread, since the first can't fill the first café alone.

The method is only a few lines: make short routes attractive, then scale rows and columns in turn until the sums are right. It is fast, runs well on graphics cards, and its "softness" makes the result smooth, so a network can learn through it ([Peyré and Cuturi, 2018](https://arxiv.org/abs/1803.00567)).

## Where you meet it

* Comparing **real and generated** pictures. The well-known FID score is a transport distance between two normal distributions.
* **Matching** things: words of two languages, or cells before and after a treatment.
* **Drift:** how far the inputs of a system have moved since last month, in the units of the input itself.

## Its price

* **You must choose the distance.** Between temperatures it's obvious. Between two pictures or two sentences it isn't, and the result is only as sensible as your choice.
* **Cost.** With n points on each side the table has n² entries.
* **Many dimensions.** From samples it can only be estimated roughly, and the number of samples you need explodes as dimensions are added.
* **Strangers.** It moves **everything**. One far-off wrong value has a long way to go, and adds a lot.

## Practise

<details><summary>One pile is at 0. The other is half at −1 and half at 1. What is the distance?</summary>
1: each half travels a distance of 1. The averages are equal, and yet the piles differ.
</details>

<details><summary>When is KL the better choice?</summary>
When the values have no distance, such as words or categories, and when you want to measure surprise or the length of a code.
</details>

## Key terms

* **Transport plan:** how much is moved from each place to each other place.
* **Wasserstein distance:** the cost of the cheapest plan.
* **Sinkhorn's method:** finding a slightly blurred best plan by scaling rows and columns in turn.
