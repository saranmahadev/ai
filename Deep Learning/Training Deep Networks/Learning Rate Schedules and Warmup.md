The best step size changes during training: cautious at the very start, large in the middle, small at the end. A **schedule** sets it step by step.

**You need:** [[Learning Rate]] and [[Optimisers for Deep Networks]].

![Three schedules over training: step decay, cosine decay, and warmup followed by cosine.](_figures/schedules.svg)

## Why one rate is not enough

A large rate covers ground quickly and then keeps jumping around the bottom. A small one settles accurately and takes too long to arrive. A schedule uses each when it suits.

## The common shapes

* **Step decay:** cut the rate at fixed points.
* **Cosine:** fall smoothly to near zero ([Loshchilov and Hutter, 2016](https://arxiv.org/abs/1608.03983)).
* **Warmup:** rise from zero over the first few hundred or thousand steps.

## Why warm up

At the start weights are random, gradients erratic, and Adam's estimates rest on very few samples. Large batches make this worse (Goyal and others, [2017](https://arxiv.org/abs/1706.02677)).

## In code

```python
import math

def lr_at(t, total=1000, warmup=100, peak=3e-4, floor=0.0):
    if t < warmup:
        return peak * t / warmup
    progress = (t - warmup) / (total - warmup)
    return floor + 0.5 * (peak - floor) * (1 + math.cos(math.pi * progress))

for t in (0, 50, 100, 325, 550, 775, 1000):
    print(f"step {t:4}  lr {lr_at(t):.2e}")
```

```output
step    0  lr 0.00e+00
step   50  lr 1.50e-04
step  100  lr 3.00e-04
step  325  lr 2.56e-04
step  550  lr 1.50e-04
step  775  lr 4.39e-05
step 1000  lr 0.00e+00
```

## Reading the schedule

The rate climbs from 0 to its peak of 3e-4 at step 100, then follows half a cosine down to 0 at step 1,000. Note that the total number of steps is built into the shape: if you decide to train longer, the schedule must change too.

## Finding the peak rate

**Range test:** raise the rate steadily over a short run and watch the loss. Choose a value somewhat below where it starts to rise ([Smith, 2015](https://arxiv.org/abs/1506.01186)).

## Practise

<details><summary>Total steps double. Should the schedule be stretched?</summary>
Yes: cosine decay is defined relative to the total length.
</details>

## Key terms

* **Warmup:** a gradual start to the learning rate.
