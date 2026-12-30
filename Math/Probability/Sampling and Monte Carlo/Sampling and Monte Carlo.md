**Monte Carlo** methods answer a question by drawing random samples and averaging. They work where exact sums or integrals are hopeless, including in thousands of dimensions.

**You need:** [[Law of Large Numbers]], [[Central Limit Theorem]] and [[Continuous Distributions]].

## The estimator

To find E[g(X)], draw n values and average g. It is unbiased, converges by the law of large numbers, and its standard error is (standard deviation of g)/√n, **whatever the dimension**. The price: ten times more accuracy needs a hundred times more samples.

```python
import numpy as np
rng = np.random.default_rng(0)
for n in (100, 10_000, 1_000_000):
    pts = rng.random((n, 2))
    inside = (pts ** 2).sum(axis=1) < 1
    estimate = 4 * inside.mean()
    error = 4 * inside.std() / np.sqrt(n)
    print(f"{n:9}  pi ~ {estimate:.4f}  standard error {error:.4f}")
```

```output
      100  pi ~ 2.9200  standard error 0.1776
    10000  pi ~ 3.1516  standard error 0.0164
  1000000  pi ~ 3.1410  standard error 0.0016
```

## Darts at a square

Throw darts at random into a square and count those inside the quarter circle: the share tends to π/4. Nothing about the circle's formula is needed, only a way to test each dart.

## Where random numbers come from

Computers run a deterministic **pseudo-random** generator from a **seed**. Fixing the seed makes a run repeatable.

## Making other distributions

**Inverse transform.** If U is uniform on 0 to 1 and F is a cumulative distribution, F⁻¹(U) has distribution F, since P(F⁻¹(U) ≤ x) = P(U ≤ F(x)) = F(x).

```python
u = rng.random(1_000_000)
x = -np.log(1 - u) / 0.5                     # exponential, rate 0.5
print(round(float(x.mean()), 3), round(float(np.mean(x > 3)), 4), round(float(np.exp(-1.5)), 4))
```

```output
1.998 0.2228 0.2231
```

For a categorical choice, lay the probabilities end to end and see where U lands. A language model picks its next token this way.

Gaussians come from pairs of uniforms by the **Box–Muller** transform (1958).

## The lessons

When the inverse is unavailable, [[Rejection and Importance Sampling]] reuse an easier distribution. When even the normalising constant is unknown, [[Markov Chain Monte Carlo]] walks to the answer.

## In AI

Mini-batch gradients, dropout, data augmentation, text generation and many reinforcement-learning estimates are Monte Carlo.

## Practise

<details><summary>How many more samples halve the error?</summary>
Four times as many.
</details>

## Key terms

* **Monte Carlo:** estimation by random sampling.
* **Inverse transform sampling:** pushing uniforms through an inverse cumulative distribution.
* **Seed:** the starting point of a pseudo-random sequence.
