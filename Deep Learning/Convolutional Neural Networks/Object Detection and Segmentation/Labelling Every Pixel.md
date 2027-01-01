Segmentation needs an answer as large as the picture. But a convolutional network understands a picture by **shrinking** it. The trick is to shrink, understand, and then climb back up without losing the edges.

**You need:** [[Object Detection and Segmentation]], [[Padding, Stride and Pooling]] and [[Residual and Skip Connections]].

## Knowing what, or knowing where

To tell road from river, a pixel needs to know what surrounds it, far away. Networks get that wide view by pooling, which halves the resolution again and again ([[Receptive Fields and Depth]]). After five halvings a 512-pixel picture is 16 pixels wide. The network knows there is a river. It no longer knows, to within 32 pixels, where the bank is.

Enlarging the small answer does not bring the detail back:

```python
import numpy as np

truth = np.zeros((32, 32), int)
for r in range(32):                                    # a winding river, 5 pixels wide
    centre = int(16 + 8 * np.sin(r / 5))
    truth[r, centre - 2:centre + 3] = 1

def shrink_and_enlarge(mask, k):
    small = mask.reshape(32 // k, k, 32 // k, k).mean((1, 3)) > 0.5       # one answer per k x k block
    return small.repeat(k, 0).repeat(k, 1).astype(int)

for k in (1, 2, 4, 8):
    out = shrink_and_enlarge(truth, k)
    iou = (out & truth).sum() / (out | truth).sum()
    print(f"answer at 1/{k} size: pixel accuracy {np.mean(out == truth):.0%}, IoU with the river {iou:.2f}")
```

```output
answer at 1/1 size: pixel accuracy 100%, IoU with the river 1.00
answer at 1/2 size: pixel accuracy 96%, IoU with the river 0.78
answer at 1/4 size: pixel accuracy 91%, IoU with the river 0.53
answer at 1/8 size: pixel accuracy 84%, IoU with the river 0.00
```

Even with every block answered **perfectly**, thin things dissolve. At one eighth of the size the river has vanished, and the pixel accuracy is still 84%, because most of the picture is land. That is also a warning about the measure.

## Down, up, and across

[U-Net](https://arxiv.org/abs/1505.04597) (2015), made for microscope images, solved it with a shape that gave it its name:

![Down the left side the picture shrinks and meaning grows; up the right side it is enlarged; bridges carry fine detail across at each size.](_figures/unet.svg)

* **Down:** shrink step by step, learning *what* is there.
* **Up:** enlarge step by step, back to full size.
* **Across:** at each size, copy the detailed maps from the way down and join them to the way up.

The bridges are the idea that matters. The deep path says "river, roughly here", the bridge says "there is a sharp edge exactly here", and together they give a clean outline. The same shape turned out to suit other jobs in which the output is a picture, including the denoisers in many [[Diffusion Models|diffusion models]].

An alternative keeps the resolution and widens the view instead, by spreading each filter's points apart: **dilated** convolutions. It costs more memory, since the maps stay large.

## Telling objects apart

A class per pixel does not separate two touching dogs. [Mask R-CNN](https://arxiv.org/abs/1703.06870) (2017) does the simple thing: detect boxes first, then draw a mask inside each one.

[Segment Anything](https://arxiv.org/abs/2304.02643) (2023) changed the question. It was trained on a billion masks to outline **whatever you point at**, without naming it. It is very useful for labelling data quickly. It does not know what the thing is.

## Where it goes wrong

* **Thin and small things** disappear first: wires, poles, distant people. Check them separately; the average will not show it.
* **Labels are fuzzy at the edges.** Two people outlining the same tumour disagree by a few pixels. A model cannot be judged more finely than people agree with each other.
* **Memory.** Full-size maps are large, so big pictures are often cut into tiles, and errors gather along the seams. Overlap the tiles.

## Practise

<details><summary>What would happen to U-Net without the bridges?</summary>
Masks in roughly the right place with blurred, blocky outlines; thin objects would be lost.
</details>

<details><summary>Pixel accuracy is 97% and the model never finds the crack in the metal. How?</summary>
Cracks cover very few pixels. Predicting "no crack" everywhere scores highly. Measure IoU on the crack class.
</details>

## Key terms

* **Skip connection (in U-Net):** a bridge carrying detailed maps from the shrinking path to the enlarging one.
* **Upsampling:** making a map larger.
