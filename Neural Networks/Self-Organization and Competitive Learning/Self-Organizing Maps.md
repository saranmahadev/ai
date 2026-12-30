A **self-organizing map** arranges units on a grid so that neighbouring units respond to similar inputs. It turns high-dimensional data into a picture, with no labels.

**You need:** [[Norms and Distance]].

![The unit closest to an input wins; it and its grid neighbours move towards the input.](_figures/som.svg)

## Why the neighbours move too

If only the winner moved, the units would cluster the data but their positions on the grid would mean nothing. Dragging neighbours along makes units that are close on the grid learn similar things, so the grid becomes a map.

## The rule

For each input: find the unit whose weight vector is closest (the **winner**), then move the winner **and its grid neighbours** towards the input, by less the farther they are on the grid. Shrink the step and the neighbourhood over time.

```bench
id: som-train
title: Watch a map unfold
fallback: Step through training and watch the grid stretch over the data.
```

## A map of handwritten digits

Each cell shows which digit it most often wins:

```python
import numpy as np
from sklearn.datasets import load_digits
digits = load_digits()
X, y = digits.data / 16.0, digits.target
rng = np.random.default_rng(0)
side = 8
grid = np.array([(r, c) for r in range(side) for c in range(side)])
units = X[rng.choice(len(X), side * side)].copy()

steps = 6000
for t in range(steps):
    x = X[rng.integers(len(X))]
    win = np.argmin(((units - x) ** 2).sum(1))                    # the best matching unit
    frac = t / steps
    radius = 3.0 * (1 - frac) + 0.5 * frac                        # neighbourhood shrinks
    near = np.exp(-((grid - grid[win]) ** 2).sum(1) / (2 * radius ** 2))
    units += (0.5 * (1 - frac) + 0.01) * near[:, None] * (x - units)

best = np.argmin(((X[:, None] - units[None]) ** 2).sum(2), axis=1)
for r in range(side):
    row = []
    for c in range(side):
        hits = y[best == r * side + c]
        row.append(str(np.bincount(hits).argmax()) if len(hits) else "·")
    print(" ".join(row))
```

```output
6 6 6 1 1 8 2 2
6 6 6 4 1 8 2 2
6 4 4 4 2 8 8 3
0 0 4 4 1 3 3 3
0 0 4 4 9 8 2 3
0 0 5 4 7 7 2 3
9 9 5 5 5 8 3 7
9 5 5 5 5 5 8 7
```

Labels were used only to **print** the map. Equal digits form connected regions, and digits that look alike sit near each other.

## Reading the map

The sixes occupy the top left corner, the fives the bottom, the zeros the left side, and the 4s sit between. Nobody told the map about digits. Where the regions are muddled, such as the scattered 8s, the images themselves overlap with several others.

## Uses and limits

Exploration and visualisation of customer, sensor or gene data. There is no single objective it minimises, the result depends on the schedule and start, and distances on the grid are only roughly meaningful. Today [[t-SNE and UMAP]] are more common for pictures.

Source: Kohonen, [Self-organized formation of topologically correct feature maps](https://doi.org/10.1007/BF00337288) (1982).

## Practise

<details><summary>What would happen with no neighbourhood at all?</summary>
Units would still cluster the data, but their positions on the grid would mean nothing.
</details>

## Key terms

* **Best matching unit:** the winner for an input.
