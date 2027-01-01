A detector draws a box around a cat, three pixels to the left of where a person drew it. Is it right? Exact equality would fail every box ever predicted, so we measure **how much two boxes agree**.

**You need:** [[Object Detection and Segmentation]].

## The measure

**Intersection over union** is the area the two boxes share, divided by the area they cover together. It is 1 for identical boxes and 0 for boxes that do not touch.

```python
def iou(a, b):                                   # a box is (left, top, right, bottom)
    w = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    h = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    area = lambda r: (r[2] - r[0]) * (r[3] - r[1])
    return w * h / (area(a) + area(b) - w * h)

truth = (0, 0, 10, 10)
for name, box in (("identical", (0, 0, 10, 10)), ("slid by 1", (1, 0, 11, 10)), ("slid by 1 both ways", (1, 1, 11, 11)),
                  ("slid by half", (5, 0, 15, 10)), ("inside, half the size", (0, 0, 5, 10)), ("far away", (20, 20, 30, 30))):
    print(f"{name:22} {iou(truth, box):.2f}")
```

```output
identical              1.00
slid by 1              0.82
slid by 1 both ways    0.68
slid by half           0.33
inside, half the size  0.50
far away               0.00
```

The `max(0, …)` matters. For boxes that do not touch, the width of the overlap comes out negative, and two negative sides would multiply to a positive area.

```bench
id: iou-box
title: Intersection over union
fallback: Move a predicted box and watch its overlap with the true box.
```

## It is stricter than it looks

A box of the right size, off by half its width, shares half its area with the truth. It looks "half right", and scores 0.33, because the two half-boxes that do **not** match both count in the union. At the usual pass mark of 0.5 it fails.

Dividing by the union is also what stops cheating. A box around the whole picture contains every object completely. Measured by how much of the object it covers, it would be perfect; by IoU it is nearly 0.

## Small objects are judged harder

```python
for size in (100, 20, 8):
    print(f"{size:3} px object, box off by 2 px each way: IoU {iou((0, 0, size, size), (2, 2, size + 2, size + 2)):.2f}")
```

```output
100 px object, box off by 2 px each way: IoU 0.92
 20 px object, box off by 2 px each way: IoU 0.68
  8 px object, box off by 2 px each way: IoU 0.39
```

The same two-pixel slip is nothing for a large object and a failure for a small one. When a detector scores badly on small objects, part of the reason may be this, and part may be the people who drew the true boxes, who are also a pixel or two off.

## Where it goes wrong

**It is blind at zero.** A box just beside the object and one in the far corner both score 0. As a training signal that is useless: it does not say which way to move. Losses based on IoU therefore add a term for the distance between the boxes ([Generalized IoU](https://arxiv.org/abs/1902.09630), 2019, was the first widely used one).

**It is blind to what is inside.** Two boxes can overlap well while one of them cuts off the head. If that matters, a mask is the better output.

## Practise

<details><summary>Two boxes of area 100 share an area of 50. What is their IoU?</summary>
50 / (100 + 100 − 50) = 0.33.
</details>

<details><summary>Why not use the shared area divided by the area of the true box?</summary>
A box covering the whole picture would score 1 for every object.
</details>

## Key terms

* **Intersection over union (IoU):** shared area divided by total area covered.
