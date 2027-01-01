A café has two reviews, both five stars. Another has 480 good ones out of 500. Which would you trust more? Dividing says the first, 100% against 96%. Common sense says otherwise, and there is a simple way to do the sum that agrees with it.

**You need:** [[Bayes Theorem]], [[Continuous Distributions]] and [[Maximum Likelihood]].

## Start with a few imaginary reviews

Before seeing any review you already know something: most cafés please most people, and few please everybody. Express that as **imaginary** reviews, say 8 good and 2 bad. Then add the real ones and divide.

```python
def estimate(good, bad, a=8, b=2):
    return (a + good) / (a + b + good + bad)

for name, good, bad in (("two perfect reviews", 2, 0), ("480 of 500", 480, 20), ("no reviews yet", 0, 0), ("one bad review", 0, 1)):
    plain = f"{good / (good + bad):.3f}" if good + bad else "  ?  "
    print(f"{name:20} divide: {plain}   with imaginary reviews: {estimate(good, bad):.3f}")
```

```output
two perfect reviews  divide: 1.000   with imaginary reviews: 0.833
480 of 500           divide: 0.960   with imaginary reviews: 0.957
no reviews yet       divide:   ?     with imaginary reviews: 0.800
one bad review       divide: 0.000   with imaginary reviews: 0.727
```

The order is now sensible. Two reviews barely move the starting belief, 500 drown it. A café without reviews gets an answer and not an error, and one bad review does not condemn it to zero.

## It is exactly Bayes

This is no mere trick. Describe your belief about the unknown rate p with a density of this shape, called the **Beta distribution**:

$$f(p) \propto p^{\,a-1}(1-p)^{\,b-1}$$

Seeing k successes and m failures has likelihood pᵏ(1 − p)ᵐ. [[Bayes Theorem]] multiplies the two, and the powers simply add:

$$p^{\,a+k-1}(1-p)^{\,b+m-1}$$

The result has the **same shape**, with a + k and b + m in place of a and b. Learning from data has become counting. A prior that keeps its shape in this way is called **conjugate**.

Its average is a/(a + b), which is the sum in the code.

## More than one number

You get a whole distribution, so you can also ask how sure you are:

```python
import numpy as np
rng = np.random.default_rng(0)
for name, good, bad in (("two perfect reviews", 2, 0), ("480 of 500", 480, 20)):
    p = rng.beta(8 + good, 2 + bad, 200_000)
    lo, hi = np.percentile(p, [2.5, 97.5])
    print(f"{name:20} very likely between {lo:.2f} and {hi:.2f}   chance of being above 0.9: {(p > 0.9).mean():.2f}")
```

```output
two perfect reviews  very likely between 0.59 and 0.98   chance of being above 0.9: 0.30
480 of 500           very likely between 0.94 and 0.97   chance of being above 0.9: 1.00
```

The first café might be anything from mediocre to excellent. The second is known to within a few points.

## Choosing a and b

| Prior | Says |
| --- | --- |
| a = 1, b = 1 | every rate is equally believable |
| a = 8, b = 2 | about 0.8, as sure as after 10 reviews |
| a = 80, b = 20 | about 0.8, as sure as after 100 |

The ratio sets **where** you start, and the sum sets **how stubborn** you are. If you have hundreds of cafés, choose a and b so that the distribution matches how their rates vary. Then the data has chosen the prior.

With a = b = 1, the estimate is (k + 1)/(n + 2). That is the "add one" rule for counts, found by Laplace in the eighteenth century. It is still used so that a word never seen does not get probability zero.

## When it does not fit

* **The rate changes over time.** Old reviews count as much as new ones. Let old counts fade, for instance by multiplying them by 0.99 each day.
* **Results are not independent.** Ten reviews from the owner's family are not ten pieces of evidence.
* **More than two outcomes.** The same idea works with one imaginary count per outcome (the **Dirichlet** distribution).
* **Other quantities.** Most models have no prior that keeps its shape. Then the answer must be approximated ([[Variational Inference]]) or sampled.

## Practise

<details><summary>You start with a = 2, b = 2, and see 6 successes and 2 failures. What is the estimate?</summary>
(2 + 6) / (4 + 8) = 8/12, about 0.67. Dividing alone would say 0.75.
</details>

<details><summary>Does it matter whether you update after every review or once at the end?</summary>
No. Counts add up the same way in any order.
</details>

## Key terms

* **Beta distribution:** a distribution over rates between 0 and 1, described by two counts.
* **Conjugate prior:** a prior whose shape stays the same after updating on data.
* **Pseudo-counts:** the imaginary observations a prior is worth.
