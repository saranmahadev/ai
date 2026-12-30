**Entropy** is the average surprise of a random variable: how uncertain you are before seeing the outcome.

**You need:** [[Surprise and Information]], [[Expectation]] and [[Sums and Products]].

## Definition

$$H(X) = -\sum_x p(x)\log_2 p(x)$$

Terms with p = 0 count as zero.

```python
from math import log2
def H(p): return sum(-q * log2(q) for q in p if q > 0)

for name, p in (("fair coin", [0.5, 0.5]), ("biased 90/10", [0.9, 0.1]), ("certain", [1.0]),
                ("fair die", [1 / 6] * 6), ("loaded die", [0.5] + [0.1] * 5)):
    print(f"{name:13} {H(p):.4f}")
```

```output
fair coin     1.0000
biased 90/10  0.4690
certain       0.0000
fair die      2.5850
loaded die    2.1610
```

```bench
id: entropy-bars
title: Entropy of a distribution
fallback: Reshape a distribution and see the entropy rise as it flattens and fall as it concentrates.
```

## One coin

![The entropy of a coin against the chance of heads: zero at 0 and 1, rising to one bit at one half.](_figures/binary-entropy.svg)

## Reading the values

A fair coin is 1 bit, a 90/10 coin only 0.47, a certain one 0. A fair die has more uncertainty (2.58) than a loaded one (2.16), because the loading gives you something to bet on.

## Bounds

Entropy is never negative, and is zero only for a certain outcome. With n outcomes it is at most log₂ n, reached by the uniform distribution. To see why, compare any p with the uniform: log₂ n − H(p) is a [[KL Divergence]], which cannot be negative.

## Twenty questions

The best yes/no questioning strategy needs about H questions on average, never fewer. See [[Source Coding and Compression]].

## Where it appears

Decision trees choose the split that lowers entropy most. Reinforcement learners add an entropy bonus to keep exploring. A language model's output entropy shows how torn it is about the next token.

## Practise

<details><summary>Four outcomes with probabilities 1/2, 1/4, 1/8, 1/8. Entropy?</summary>
0.5 + 0.5 + 0.375 + 0.375 = 1.75 bits.
</details>

## Key terms

* **Entropy:** expected surprise.
