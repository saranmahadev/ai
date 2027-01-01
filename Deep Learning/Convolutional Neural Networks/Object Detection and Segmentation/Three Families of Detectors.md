A network has a fixed number of outputs. A picture holds any number of objects. Detectors fall into three families, according to how they get round that.

**You need:** [[Object Detection and Segmentation]] and [[Removing Duplicate Boxes]].

## Two stages: look, then look closer

First find regions that might contain **something**, then examine each one and say what it is. Like a person scanning a crowd and then studying a face.

[Faster R-CNN](https://arxiv.org/abs/1506.01497) (2015) made both stages one network. The second stage sees only promising regions, cut out and resized, so it is accurate, especially for small objects. The price is time that grows with the number of regions.

## One stage: ask every square at once

Lay a grid over the picture and let every cell answer at the same moment: is there an object centred here, what is it, and how big? [YOLO](https://arxiv.org/abs/1506.02640) (2015), "you only look once", made this famous. It is fast enough for video.

Some numbers show what "every cell" means:

```python
image = 640
total = 0
for stride in (8, 16, 32):                       # a cell covers this many pixels across
    cells = (image // stride) ** 2
    total += cells
    print(f"cells of {stride:2} px: {image // stride:2} x {image // stride:2} = {cells:5} answers, good for {'small' if stride == 8 else 'medium' if stride == 16 else 'large'} objects")
objects = 7
print(f"{total:,} answers for {objects} objects: {objects / total:.2%} of cells have something to find")
```

```output
cells of  8 px: 80 x 80 =  6400 answers, good for small objects
cells of 16 px: 40 x 40 =  1600 answers, good for medium objects
cells of 32 px: 20 x 20 =   400 answers, good for large objects
8,400 answers for 7 objects: 0.08% of cells have something to find
```

Three grids, because objects come in different sizes. And more than 99.9% of the answers should be "nothing". Left alone, that flood of easy "nothing" drowns the few cells that matter; **focal loss** ([2017](https://arxiv.org/abs/1708.02002)) fixed it by making easy answers count for little, and closed most of the accuracy gap with two-stage detectors.

Neighbouring cells see the same object, so duplicates must still be removed.

## Set prediction: fill in a form

[DETR](https://arxiv.org/abs/2005.12872) (2020) hands a Transformer a form with, say, 100 blank lines. Each line may be filled with one object or marked "no object". During training, predictions and true objects are paired **one to one**, so a second box on the same cat counts as a mistake. The model learns not to produce echoes, and no clean-up step is needed.

Because the lines can "see" each other through attention, one can say "that cat is taken". The first version was slow to train and weak on small objects; later ones fixed much of both.

## Choosing

| | Strong at | Weak at |
| --- | --- | --- |
| two-stage | accuracy, small objects | speed |
| one-stage | speed, small devices, live video | crowds, without tuning |
| set prediction | no hand-tuned clean-up, easy to extend | needs more data and training time |

The differences are smaller than they were in 2015, and today the **data** usually matters more than the family. Start from a model pretrained on a large public set, such as COCO, and fine-tune it on a few hundred pictures of your own. Change family only if you can name what is going wrong.

## Practise

<details><summary>DETR has 100 lines. What happens with a picture of 300 birds?</summary>
At most 100 can be reported. The number of lines must exceed the most objects you expect.
</details>

<details><summary>Why does a one-stage detector need duplicates removed when DETR does not?</summary>
In a grid, several cells are each rewarded for reporting the object they see. In DETR each object is matched to exactly one line, so a repeat is punished in training.
</details>

## Key terms

* **Two-stage detector:** proposes regions, then classifies them.
* **One-stage detector:** predicts boxes directly from every cell of a grid.
* **Set prediction:** producing all objects together, matched one to one with the truth.
