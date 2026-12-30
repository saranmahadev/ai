Each filter produces a **feature map** showing where its pattern occurs. A layer runs many filters, and their maps become the **channels** the next layer reads.

**You need:** [[The Convolution Operation]] and [[Dot Product]].

## One filter, one question

Each filter asks one question of every location: is this pattern here? Sixty-four filters ask sixty-four questions, and the next layer sees sixty-four answers at each position and can ask about **combinations** of them.

## Shapes

A filter is as deep as its input: over C channels it is k×k×C. With F filters the output has F channels.

$$\text{parameters} = (k\cdot k\cdot C + 1)\cdot F$$

```python
def params(k, channels_in, filters):
    return (k * k * channels_in + 1) * filters

for name, args in (("first layer, RGB", (3, 3, 64)), ("deeper layer", (3, 256, 512)), ("1×1 mixing", (1, 512, 128))):
    print(f"{name:18} {params(*args):>10,}")
```

```output
first layer, RGB        1,792
deeper layer        1,180,160
1×1 mixing             65,664
```

## Several filters

```python
import numpy as np
image = np.zeros((5, 5)); image[1:4, 1:4] = 1            # a bright square
for name, k in (("vertical edges", [[-1, 0, 1]] * 3), ("horizontal edges", [[-1] * 3, [0] * 3, [1] * 3])):
    out = [[int(np.sum(image[r:r + 3, c:c + 3] * np.array(k))) for c in range(3)] for r in range(3)]
    print(f"{name:17}", out)
```

```output
vertical edges    [[2, 0, -2], [3, 0, -3], [2, 0, -2]]
horizontal edges  [[2, 3, 2], [0, 0, 0], [-2, -3, -2]]
```

## What gets learned

Nobody writes the filters; training finds them. In image networks the first layer typically learns edges and colour blobs, and later layers respond to textures, parts and whole objects ([Zeiler and Fergus, 2013](https://arxiv.org/abs/1311.2901)). Height and width shrink with depth while channels grow: less "where", more "what".

## Reading the counts

The first layer on RGB costs 1,792 parameters. A deeper layer costs 1.18 million, because its filters are as deep as the many channels coming in. A 1×1 layer costs 65,664, which explains its use for shrinking the channel count before an expensive 3×3 layer.

## 1×1 filters

A 1×1 convolution mixes channels at each position without looking around. It is a cheap way to reduce or expand the channel count.

## Practise

<details><summary>32 filters of 5×5 on a greyscale image: parameters?</summary>
(25 + 1) × 32 = 832.
</details>

## Key terms

* **Channel:** one feature map in a stack.
