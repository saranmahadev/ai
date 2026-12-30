**Cross-entropy** is your average surprise when outcomes come from the true distribution p but you predict with q. It is the loss that trains classifiers and language models.

**You need:** [[Entropy]] and [[Surprise and Information]].

## Definition

$$H(p,q) = -\sum_x p(x)\log q(x)$$

```python
import numpy as np
p = np.array([0.7, 0.2, 0.1])
for q in (p, np.array([0.5, 0.3, 0.2]), np.array([0.1, 0.2, 0.7])):
    print(q, round(float(-(p * np.log2(q)).sum()), 4))
```

```output
[0.7 0.2 0.1] 1.1568
[0.5 0.3 0.2] 1.2796
[0.1 0.2 0.7] 2.8412
```

It is smallest when q = p, where it equals the entropy of p. [[KL Divergence]] proves it.

## As a loss

When the truth is one known class, p is one-hot and only one term survives: **minus the log of the probability you gave the right answer**.

```python
for q in (0.99, 0.6, 0.1, 0.001):
    print(q, round(float(-np.log(q)), 3))
```

```output
0.99 0.01
0.6 0.511
0.1 2.303
0.001 6.908
```

Being confidently wrong is punished without limit. Averaged over a dataset this is the negative log-likelihood, so minimising it is [[Maximum Likelihood]].

## The wrong codebook

Plan a code on the belief that q is true when p is. Common messages get long codewords and you pay for it on average. Cross-entropy is that average length; entropy is the best you could have done.

## Compute it safely

Taking the log of a softmax can underflow to log 0. Work from the raw scores:

$$\text{loss} = \log\sum_j e^{z_j} - z_{\text{true}}$$

```python
def loss(z, true):
    m = z.max()
    return float(m + np.log(np.exp(z - m).sum()) - z[true])

z = np.array([1000.0, 10.0, -5.0])
with np.errstate(divide="ignore"):
    naive = np.exp(z - z.max()) / np.exp(z - z.max()).sum()
    print(-np.log(naive[1]))
print(loss(z, 1))
```

```output
inf
990.0
```

## Perplexity

2 raised to the cross-entropy in bits (or e to the power of the loss in nats) is **perplexity**: the number of equally likely choices the model seems to face.

```python
print(round(float(np.exp(2.3026)), 2))
```

```output
10.0
```

## Why not squared error

With a sigmoid or softmax output, squared error barely moves a confidently wrong prediction; cross-entropy's gradient stays p − y ([[Derivatives of Exp, Log and Sigmoid]]).

## Practise

<details><summary>A model assigns 1/3 to each of three classes. Loss in nats?</summary>
ln 3 ≈ 1.10. A useful check for an untrained classifier.
</details>

## Key terms

* **Cross-entropy:** expected surprise under a predicted distribution.
* **Perplexity:** the exponential of cross-entropy.
