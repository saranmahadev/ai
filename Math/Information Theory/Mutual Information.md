**Mutual information** I(X; Y) is how much knowing one variable reduces uncertainty about the other. Unlike correlation, it detects any kind of dependence.

**You need:** [[Joint and Conditional Entropy]], [[KL Divergence]] and [[Independence]].

## Three equal forms

$$I(X;Y) = H(Y) - H(Y\mid X) = H(X) + H(Y) - H(X,Y) = D\big(p(x,y)\,\|\,p(x)p(y)\big)$$

The last shows it is symmetric, never negative, and zero exactly when the two are independent.

```python
import numpy as np
def H(p):
    p = np.asarray(p, float).ravel()
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())
def MI(J): return H(J.sum(axis=1)) + H(J.sum(axis=0)) - H(J)

print(round(MI(np.array([[0.30, 0.20], [0.05, 0.45]])), 4))
print(round(MI(np.outer([0.5, 0.5], [0.35, 0.65])), 4) + 0.0)
```

```output
0.2141
0.0
```

## Where correlation sees nothing

```python
J = np.zeros((3, 2))                 # x in {-1, 0, 1}, y = x squared
J[0, 1] = J[1, 0] = J[2, 1] = 1 / 3
x, y = np.array([-1, 0, 1]), np.array([0, 1])
cov = x @ J @ y - (x @ J.sum(axis=1)) * (y @ J.sum(axis=0))
print(round(float(cov), 6) + 0.0, round(MI(J), 4))
```

```output
0.0 0.9183
```

## Overlapping circles

Picture the uncertainty in X and in Y as two circles. Mutual information is the overlap: what knowing either one tells you about the other.

## Information gain

A decision tree chooses the question with the most mutual information with the label.

```python
# rows: has the word "prize" (yes, no); columns: spam, not spam  (counts out of 100)
prize = np.array([[30, 2], [10, 58]]) / 100
long_message = np.array([[22, 33], [18, 27]]) / 100
print(round(MI(prize), 3), round(MI(long_message), 3) + 0.0)
```

```output
0.453 0.0
```

## Processing cannot add information

If Z is computed from Y alone, then I(X; Z) ≤ I(X; Y) (the **data processing inequality**). No layer can create information about the input's cause; it can only keep or discard it, or make it easier to use.

## Estimating it

For tables, counting works. For continuous or high-dimensional data it is notoriously hard. Contrastive methods such as InfoNCE maximise a lower bound on it.

## Practise

<details><summary>What is I(X; X)?</summary>
H(X).
</details>

## Key terms

* **Mutual information:** the reduction in uncertainty about one variable from knowing another.
* **Information gain:** the same quantity, used to choose a split.
