For tables of data, gradient-boosted trees are very often the strongest choice. **XGBoost** (Chen and Guestrin, 2016) and **LightGBM** (Ke and others, 2017) are the best known libraries.

**You need:** [[Gradient Boosting]].

## XGBoost's objective

Each round approximates the loss to second order. For example i let gᵢ be the first and hᵢ the second derivative of the loss at the current prediction. A tree with leaf values wⱼ is charged

$$\sum_j \Big[G_j w_j + \tfrac12 (H_j + \lambda) w_j^2\Big] + \gamma \cdot \text{leaves}$$

where Gⱼ and Hⱼ sum g and h over leaf j. Each leaf is a parabola, so

$$w_j^* = -\frac{G_j}{H_j + \lambda}, \qquad \text{gain} = \tfrac12\left[\frac{G_L^2}{H_L+\lambda} + \frac{G_R^2}{H_R+\lambda} - \frac{G^2}{H+\lambda}\right] - \gamma$$

The penalties λ and γ are built into the choice of every split.

## One split by hand

Log loss: g = p − y and h = p(1 − p).

```python
import numpy as np
x = np.array([1, 2, 3, 4, 5, 6])
y = np.array([0, 0, 1, 0, 1, 1])
p = np.full(6, 0.5)
g, h = p - y, p * (1 - p)

def score(G, H, lam=1.0):
    return G ** 2 / (H + lam)

for cut in (1.5, 2.5, 3.5, 4.5, 5.5):
    L = x <= cut
    gain = 0.5 * (score(g[L].sum(), h[L].sum()) + score(g[~L].sum(), h[~L].sum()) - score(g.sum(), h.sum()))
    print(f"cut {cut}: gain {gain:.3f}   leaf values {-g[L].sum() / (h[L].sum() + 1):+.2f} {-g[~L].sum() / (h[~L].sum() + 1):+.2f}")
```

```output
cut 1.5: gain 0.156   leaf values -0.40 +0.22
cut 2.5: gain 0.583   leaf values -0.67 +0.50
cut 3.5: gain 0.143   leaf values -0.29 +0.29
cut 4.5: gain 0.583   leaf values -0.50 +0.67
cut 5.5: gain 0.156   leaf values -0.22 +0.40
```

## Reading the gains

The cuts at 2.5 and 4.5 tie at 0.583, well above the others at about 0.15. The method takes one of the best and gives each side a modest correction, limited by λ.

## What makes the libraries fast

* **Histograms:** bucket each feature, then only try bucket edges.
* **Leaf-wise growth** (LightGBM): split the leaf with the largest gain.
* **Missing values:** each split learns which side they go to.

## Typical use

```python no-run
import lightgbm as lgb

model = lgb.LGBMClassifier(n_estimators=2000, learning_rate=0.03, num_leaves=31)
model.fit(X_train, y_train, eval_set=[(X_val, y_val)],
          callbacks=[lgb.early_stopping(100)])
```

Set a small rate and many rounds, and let early stopping pick the number. Then tune tree size, minimum leaf size, row and column sampling.

## Where it struggles

Extrapolating beyond the training range, and raw images, audio or text, where neural networks learn the features.

## Sources

* Tianqi Chen and Carlos Guestrin, [XGBoost: A Scalable Tree Boosting System](https://arxiv.org/abs/1603.02754), 2016.

## Practise

<details><summary>What happens to leaf values as λ grows?</summary>
They shrink toward zero.
</details>

## Key terms

* **Early stopping:** ending training when validation error stops improving.
