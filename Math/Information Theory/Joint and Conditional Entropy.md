With two variables we can ask how uncertain the pair is, and how uncertain one remains once the other is known.

**You need:** [[Entropy]] and [[Joint and Marginal Distributions]].

## Definitions

H(X, Y) is the entropy of the pair. H(Y | X) is the entropy of Y for each value of X, averaged over X.

## The chain rule

Since p(x, y) = p(x) p(y | x), taking −log turns the product into a sum, and averaging gives

$$H(X,Y) = H(X) + H(Y \mid X)$$

```python
import numpy as np
def H(p):
    p = np.asarray(p, float).ravel()
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())

J = np.array([[0.30, 0.20], [0.05, 0.45]])        # sky (rows) by weather (columns)
px, py = J.sum(axis=1), J.sum(axis=0)
H_y_given_x = sum(px[i] * H(J[i] / px[i]) for i in range(2))
print(round(H(J), 4), round(H(px) + H_y_given_x, 4))
print(round(H(py), 4), round(H_y_given_x, 4))
```

```output
1.72 1.72
0.9341 0.72
```

Knowing the sky lowers the uncertainty about rain.

## Knowing helps on average, not always

H(Y | X) is never more than H(Y). But one particular observation **can** make you less certain.

```python
J = np.array([[0.89, 0.01], [0.05, 0.05]])
print(round(H(J.sum(axis=0)), 3), round(H(J[1] / J[1].sum()), 3))
```

```output
0.327 1.0
```

## Why one observation can add doubt

Usually the sky is clear and rain very unlikely, so you feel sure. Seeing clouds moves you to even odds, more uncertain than before. On average over all days, looking at the sky still helps.

## Extremes

If Y is determined by X, H(Y | X) = 0. If they are independent, H(Y | X) = H(Y).

## Practise

<details><summary>X is a fair die and Y says whether it is even. H(Y | X) and H(X | Y)?</summary>
0 and log₂ 3 ≈ 1.585.
</details>

## Key terms

* **Conditional entropy:** uncertainty left in one variable once another is known.
