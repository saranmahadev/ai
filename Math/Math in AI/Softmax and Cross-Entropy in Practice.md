With many classes, a network gives one score (a **logit**) to each. **Softmax** turns scores into probabilities and **cross-entropy** scores them against the truth.

**You need:** [[Exponential and Logarithmic Functions]], [[Cross-Entropy]], [[Probability Rules]] and [[Numerical Stability]].

## Softmax

$$p_i = \frac{e^{z_i}}{\sum_j e^{z_j}}$$

Positive, summing to 1, and unchanged if a constant is added to every score.

```python
import numpy as np
def softmax(z, T=1.0):
    z = z / T
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)

z = np.array([2.0, 1.0, 0.1])
print(np.round(softmax(z), 3))
for true in (0, 2):
    p = softmax(z)
    print("true", true, " loss", round(float(-np.log(p[true])), 3), " gradient", np.round(p - np.eye(3)[true], 3))
```

```output
[0.659 0.242 0.099]
true 0  loss 0.417  gradient [-0.341  0.242  0.099]
true 2  loss 2.317  gradient [ 0.659  0.242 -0.901]
```

The gradient is **p − y**: negative on the true class, pushing its score up, positive on the others.

## Temperature

Dividing the scores by T before the softmax sharpens (T < 1) or flattens (T > 1) the result.

```python
for T in (0.5, 1, 4, 100):
    print(f"T={T:<4}", np.round(softmax(z, T), 2))
```

```output
T=0.5  [0.86 0.12 0.02]
T=1    [0.66 0.24 0.1 ]
T=4    [0.42 0.32 0.26]
T=100  [0.34 0.33 0.33]
```

Language models use it to trade safety against variety ([[Generative AI]]).

## Reading the temperatures

At T = 0.5 the top class takes 0.86, at T = 1 0.66, at 4 only 0.42, and at 100 the three are nearly equal. The order of the classes never changes; only how decided the answer is.

## A batch

```python
Z = np.array([[2.0, 1.0, 0.1], [0.0, 0.0, 0.0], [-1.0, 3.0, 0.0]])
targets = np.array([0, 2, 1])
P = softmax(Z)
losses = -np.log(P[np.arange(3), targets])
print(np.round(losses, 3), " mean", round(float(losses.mean()), 3))
```

```output
[0.417 1.099 0.066]  mean 0.527
```

The second row is a model with no opinion: its loss is ln 3.

```bench
id: logits-to-loss
title: From scores to probabilities to loss
fallback: Set three scores, a temperature and the true class and see probabilities, loss and gradient.
```

**Try this**

1. Make the model confidently wrong.
2. Lower the temperature and watch which class gains.

## Pitfalls

Do not apply softmax and then pass the result to a loss that applies it again. Compute the loss from logits for stability.

## Practise

<details><summary>Softmax of (0, 0, 0)?</summary>
A third each.
</details>

## Key terms

* **Logit:** a raw class score.
* **Temperature:** the divisor that controls how peaked the softmax is.
