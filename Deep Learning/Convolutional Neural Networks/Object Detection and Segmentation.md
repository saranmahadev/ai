Classification names an image. **Detection** finds each object and draws a box. **Segmentation** labels every pixel.

**You need:** [[Receptive Fields and Depth]] and [[Filters, Feature Maps and Channels]].

## The outputs

| Task | Output |
| --- | --- |
| classification | one label |
| detection | a box, class and score per object |
| semantic segmentation | a class per pixel |
| instance segmentation | a separate mask per object |

## Why detection is harder

The number of objects is not known in advance, they differ in size, and most places in an image contain none. The output is a set, not a single answer.

## Overlap

**Intersection over union** compares two boxes.

```python
def iou(a, b):
    w = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    h = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    area = lambda r: (r[2] - r[0]) * (r[3] - r[1])
    return w * h / (area(a) + area(b) - w * h)

print(round(iou((0, 0, 10, 10), (5, 0, 15, 10)), 3))
```

```output
0.333
```

```bench
id: iou-box
title: Intersection over union
fallback: Move a predicted box and watch its overlap with the true box.
```

## Reading the numbers

An overlap of 0.333 means the shared area is a third of the combined area, which looks closer than it sounds and usually would not count as a match at the common threshold of 0.5.

## Removing duplicates

A detector proposes many boxes per object. **Non-maximum suppression** keeps the best and drops those that overlap it.

```python
boxes = [((10, 10, 50, 50), 0.9), ((12, 11, 52, 49), 0.8), ((60, 60, 90, 90), 0.7), ((11, 30, 49, 70), 0.6)]
kept = []
for box, score in sorted(boxes, key=lambda b: -b[1]):
    if all(iou(box, k) < 0.5 for k, _ in kept):
        kept.append((box, score))
print([score for _, score in kept])
```

```output
[0.9, 0.7, 0.6]
```

## Reading the suppression

Boxes with scores 0.9, 0.7 and 0.6 survive; the others overlapped a better one too much. Suppression has a weakness: two real objects that overlap heavily, such as people in a crowd, can lose one. Set-prediction methods avoid the step.

## Families of detectors

* **Two-stage:** propose regions, then classify ([Faster R-CNN, 2015](https://arxiv.org/abs/1506.01497)).
* **One-stage:** predict boxes directly over a grid; fast ([YOLO, 2015](https://arxiv.org/abs/1506.02640)).
* **Set prediction:** a Transformer outputs the objects with no suppression step ([DETR, 2020](https://arxiv.org/abs/2005.12872)).

## Segmentation

The network must return something the size of the input: shrink to gather context, then upsample, with skips to keep detail ([U-Net, 2015](https://arxiv.org/abs/1505.04597)). [Mask R-CNN](https://arxiv.org/abs/1703.06870) adds a mask to each detected box; [Segment Anything](https://arxiv.org/abs/2304.02643) (2023) segments whatever a user points at.

## Practise

<details><summary>Two people standing close: what risk does suppression carry?</summary>
It may delete the second person's box as a duplicate.
</details>

## Key terms

* **Non-maximum suppression:** removing overlapping lower-scored boxes.
