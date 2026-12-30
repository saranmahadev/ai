Detection and segmentation need their own scores, because "right" depends on how much boxes or masks overlap.

**You need:** [[Object Detection and Segmentation]] and [[Precision, Recall and F1]].

## Why one threshold on the score is not enough

A detector can be made cautious or eager by moving its score threshold. Average precision summarises the whole range, so two detectors are compared without picking a threshold for them.

## Average precision

Sort detections by score. A detection is correct if it overlaps a not-yet-matched true box with IoU above a threshold. Then measure the area under precision against recall.

```python
import numpy as np
correct = np.array([1, 1, 0, 1, 0, 0, 1])          # detections, best score first
objects = 5                                         # true boxes; one is never found

tp = np.cumsum(correct)
precision = tp / np.arange(1, len(correct) + 1)
recall = tp / objects
envelope = np.maximum.accumulate(precision[::-1])[::-1]        # best precision at this recall or beyond
ap = np.sum(np.diff(recall, prepend=0) * envelope)
print("precision:", np.round(precision, 2).tolist())
print("recall:   ", recall.tolist())
print(f"AP = {ap:.3f}")
```

```output
precision: [1.0, 1.0, 0.67, 0.75, 0.6, 0.5, 0.57]
recall:    [0.2, 0.4, 0.4, 0.6, 0.6, 0.6, 0.8]
AP = 0.664
```

**mAP** averages AP over classes. The COCO benchmark also averages over IoU thresholds from 0.5 to 0.95, rewarding tight boxes ([Lin and others, 2014](https://arxiv.org/abs/1405.0312)).

## Segmentation scores

```python
truth = np.zeros((10, 10), bool); truth[2:8, 2:8] = True
pred = np.zeros((10, 10), bool);  pred[3:9, 3:9] = True
inter, union = (truth & pred).sum(), (truth | pred).sum()
print(f"pixel accuracy {np.mean(truth == pred):.2f}   IoU {inter / union:.2f}   Dice {2 * inter / (truth.sum() + pred.sum()):.2f}")
```

```output
pixel accuracy 0.78   IoU 0.53   Dice 0.69
```

Pixel accuracy flatters a model when the background dominates. IoU and **Dice** look only at the object.

## Reading the three scores

The same prediction is 0.78 by pixel accuracy, 0.53 by IoU and 0.69 by Dice. Dice is never lower than IoU. Quoting whichever is highest misleads, so say which was used.

## Choosing

Fix the IoU threshold to what the use needs: counting cars tolerates loose boxes; guiding a surgical tool does not. Report per class and per object size.

## Practise

<details><summary>A segmenter predicts "background" everywhere and objects cover 2%. Pixel accuracy and IoU?</summary>
98% and 0.
</details>

## Key terms

* **mAP:** mean of average precision over classes.
* **Dice:** twice the overlap over the sum of sizes.
