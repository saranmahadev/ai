A classifier says "there is a bear in this picture". It does not say where, how many, or which pixels are bear. **Detection** and **segmentation** answer those questions, and each answer needs a different kind of output.

**You need:** [[Receptive Fields and Depth]] and [[Filters, Feature Maps and Channels]].

![The same picture of two bears, answered four ways: one label, two boxes, one bear-coloured region, two separate regions.](_figures/outputs.svg)

## Four questions about one picture

| Task | Question | Output |
| --- | --- | --- |
| classification | what is it? | one label |
| detection | what is where? | a box, a class and a score per object |
| semantic segmentation | what is each pixel? | a class per pixel |
| instance segmentation | which pixels belong to which object? | a separate mask per object |

The last two differ when objects of one kind touch. Semantic segmentation colours two hugging bears as one bear-shaped area. Instance segmentation keeps them apart, which you need if you want to count them.

Choose the least that answers your question. Boxes are far quicker to label than masks, so if counting cars is the goal, do not pay for outlines.

## Why this is harder than classifying

* **The number of answers is unknown.** A network has a fixed number of outputs; a street has any number of people.
* **Objects differ in size.** A face may fill the frame or be ten pixels wide in a crowd.
* **Most of the picture is nothing.** A detector that checks thousands of places finds an object in a handful. Trained carelessly, it learns to say "nothing" everywhere and is right almost always. [[Loss Functions for Deep Networks|Focal loss]] was invented for this.

## One idea at a time

1. [[Box Overlap (IoU)]]: when does a predicted box count as right?
2. [[Removing Duplicate Boxes]]: a detector finds the same object many times.
3. [[Three Families of Detectors]]: how a fixed network produces a varying number of answers.
4. [[Labelling Every Pixel]]: getting a full-size answer out of a network that shrinks its input.

[[Vision Tasks and Metrics]] then covers how whole systems are scored.

## Practise

<details><summary>A farmer wants to know what share of a field is weeds. Which task is it?</summary>
Semantic segmentation: an area is needed, and it does not matter where one weed ends and the next begins.
</details>

<details><summary>And to count the apples on a tree?</summary>
Detection. One box per apple is enough, and is much cheaper to label than outlines.
</details>

## Key terms

* **Object detection:** finding each object with a box, a class and a score.
* **Semantic segmentation:** giving every pixel a class.
* **Instance segmentation:** giving every object its own mask.
