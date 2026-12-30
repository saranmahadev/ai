The loss is what the network is really being asked to do. Choose it to match the output, and compute it in a way that does not overflow.

**You need:** [[Loss Functions]], [[Softmax and Cross-Entropy in Practice]] and [[Vanishing and Exploding Gradients]].

## The loss is the instruction

Training does exactly what lowers the loss, including things you did not intend. If large errors are squared, the network will bend far to shrink one outlier.

## By task

| Task | Output | Loss |
| --- | --- | --- |
| a number | linear | squared error, absolute or Huber |
| yes or no | one logit | binary cross-entropy |
| one of K | K logits | softmax cross-entropy |
| several labels at once | K logits | binary cross-entropy per label |

## Regression and outliers

```python
import numpy as np
for e in (0.5, 2.0, 20.0):
    huber = 0.5 * e * e if abs(e) <= 1 else abs(e) - 0.5
    print(f"error {e:5}:  squared {0.5 * e * e:7.2f} (gradient {e:4})   huber {huber:5.2f} (gradient {min(e, 1.0)})")
```

```output
error   0.5:  squared    0.12 (gradient  0.5)   huber  0.12 (gradient 0.5)
error   2.0:  squared    2.00 (gradient  2.0)   huber  1.50 (gradient 1.0)
error  20.0:  squared  200.00 (gradient 20.0)   huber 19.50 (gradient 1.0)
```

One outlier dominates squared error; **Huber** limits its pull.

## Do not use squared error after a sigmoid

```python
sig = lambda z: 1 / (1 + np.exp(-z))
z, y = -8.0, 1.0                                # confidently wrong
p = sig(z)
print(f"squared error gradient {(p - y) * p * (1 - p):.5f}    cross-entropy gradient {p - y:.5f}")
```

```output
squared error gradient -0.00034    cross-entropy gradient -0.99966
```

Cross-entropy cancels the sigmoid's slope, so being badly wrong gives a strong signal.

## Reading the gradients

For an output that is badly wrong, squared error after a sigmoid gives a gradient of −0.00034: the sigmoid is flat there, so the network barely learns from its worst mistakes. Cross-entropy gives −0.99966, almost the full strength. The difference is three thousandfold.

## Work from logits

```python
z, y = np.array([50.0, -50.0]), np.array([0.0, 1.0])
with np.errstate(divide="ignore"):
    naive = -(y * np.log(sig(z)) + (1 - y) * np.log(1 - sig(z)))
safe = np.maximum(z, 0) - z * y + np.log1p(np.exp(-np.abs(z)))
print("naive:", naive, "  safe:", safe)
```

```output
naive: [inf 50.]   safe: [50. 50.]
```

That is why PyTorch offers `BCEWithLogitsLoss` and `CrossEntropyLoss`, which take raw scores.

## Adjustments

* **Class weights** for rare classes.
* **Label smoothing:** aim for 0.9 rather than 1, discouraging extreme confidence ([Szegedy and others, 2015](https://arxiv.org/abs/1512.00567)).
* **Focal loss:** down-weights easy examples by (1 − p)^γ, for detection with mostly background ([Lin and others, 2017](https://arxiv.org/abs/1708.02002)).
* **Contrastive losses** pull matching pairs together and push others apart ([van den Oord and others, 2018](https://arxiv.org/abs/1807.03748)).

## Practise

<details><summary>A photo may contain both a dog and a ball. Softmax or separate sigmoids?</summary>
Separate sigmoids: softmax forces the labels to compete.
</details>

## Key terms

* **Logit:** a raw score before softmax or sigmoid.
