The **Kullback–Leibler divergence** D(p‖q) is the extra surprise you pay for believing q when the truth is p. It is what remains of cross-entropy after removing what cannot be avoided.

**You need:** [[Cross-Entropy]] and [[Entropy]].

## The decomposition

$$D(p\,\|\,q) = \sum p \log\frac{p}{q} = \underbrace{-\sum p\log q}_{H(p,q)} - \underbrace{\left(-\sum p\log p\right)}_{H(p)}$$

so **cross-entropy = entropy + KL**. In training, H(p) depends only on the data, so minimising cross-entropy **is** minimising KL.

```python
import numpy as np
p, q = np.array([0.7, 0.2, 0.1]), np.array([0.5, 0.3, 0.2])
H, CE = -(p * np.log2(p)).sum(), -(p * np.log2(q)).sum()
KL = (p * np.log2(p / q)).sum()
print(round(float(H), 4), "+", round(float(KL), 4), "=", round(float(CE), 4))
```

```output
1.1568 + 0.1228 = 1.2796
```

## Never negative

For x > 0, ln x ≤ x − 1. Apply it to x = q/p:

$$-D(p\|q) = \sum p \ln\frac{q}{p} \le \sum p\left(\frac{q}{p} - 1\right) = \sum q - \sum p = 0$$

with equality only when q = p.

## The price of a wrong belief

The two numbers on the left of the output add up to the third: 1.1568 bits that nobody could avoid, plus 0.1228 bits caused by believing q. Only the second part can be reduced by improving the model.

## Not a distance

D(p‖q) and D(q‖p) differ. If q gives zero probability to something p can produce, D(p‖q) is infinite.

```python
def kl(a, b): return float(np.sum(a * np.log2(a / b)))
a, b = np.array([0.98, 0.01, 0.01]), np.array([1 / 3, 1 / 3, 1 / 3])
print(round(kl(a, b), 3), round(kl(b, a), 3))
```

```output
1.424 2.854
```

```bench
id: kl-match
title: Match one distribution to another
fallback: Adjust a distribution to match a target and watch the two divergences, which differ.
```

## Direction changes behaviour

Fit a single bell curve to a two-humped target.

![A two-humped target with two fitted bell curves: the forward fit is wide and covers both humps, the reverse fit is narrow and sits on one hump.](_figures/forward-reverse.svg)

* **Forward**, D(p‖q): punished for missing anything p does, so q **covers** everything, including the empty middle.
* **Reverse**, D(q‖p): punished for putting mass where p has none, so q picks **one hump**.

Maximum likelihood uses the forward direction; variational inference uses the reverse.

## For two Gaussians

Against a standard normal:

$$D\big(\mathcal N(\mu,\sigma^2)\,\|\,\mathcal N(0,1)\big) = \tfrac12\left(\mu^2+\sigma^2-1-\ln\sigma^2\right)$$

This term appears in every variational autoencoder.

## Practise

<details><summary>What is D(p‖p)?</summary>
Zero.
</details>

## Sources

* Solomon Kullback and Richard Leibler, [On information and sufficiency](https://doi.org/10.1214/aoms/1177729694), *Annals of Mathematical Statistics*, 1951.

## Key terms

* **KL divergence:** expected extra surprise from using the wrong distribution.
