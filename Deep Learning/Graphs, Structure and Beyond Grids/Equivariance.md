Turn a photo of a mug by 90 degrees, and it's still a mug. Turn a molecule, and it still has the same energy. You know this before seeing any data. A network doesn't. It either has to learn it from a great many turned examples, or you **build it in**.

**You need:** [[The Convolution Operation]] and [[Data Augmentation]].

## You've seen one already

Move a picture to the right, and every feature map of a convolution moves to the right as well. The network needn't learn what a cat looks like in the top left corner **and** in the bottom right. That is why convolutions need so few weights.

There are two words for it:

* **Invariant:** the output stays the **same**. "It's a cat", wherever the cat is.
* **Equivariant:** the output changes **along with** the input. If the picture moves, the map moves.

Inside a network you want the second, since where things are still matters. At the very end, for a name, you want the first.

## Turning is not built in

Convolutions know about moving. About turning they know nothing:

```python
import numpy as np
rng = np.random.default_rng(0)
def conv(img, k):
    return np.array([[(img[i:i + 3, j:j + 3] * k).sum() for j in range(img.shape[1] - 2)] for i in range(img.shape[0] - 2)])
img, k = rng.normal(size=(10, 10)), rng.normal(size=(3, 3))

moved = np.roll(img, 2, axis=1)
print("moving: map moves along:  ", np.allclose(conv(moved, k)[:, 2:], conv(img, k)[:, :-2]))
print("turning: map turns along: ", np.allclose(conv(np.rot90(img), k), np.rot90(conv(img, k))))
```

```output
moving: map moves along:   True
turning: map turns along:  False
```

Here is the remedy for quarter turns. Use each filter in **all four** positions, and keep the four maps. If the picture is turned, the maps turn, and change places with each other. Nothing is lost:

```python
def four(img):
    return np.array([conv(img, np.rot90(k, r)) for r in range(4)])
before, after = four(img), four(np.rot90(img))
print("four maps, turned and moved on by one:", all(np.allclose(after[(r + 1) % 4], np.rot90(before[r])) for r in range(4)))
strongest = lambda m: m.max()                       # the strongest answer, over all places and all turns
print("strongest answer, original and turned:", round(strongest(before), 4), round(strongest(after), 4))
```

```output
four maps, turned and moved on by one: True
strongest answer, original and turned: 6.8415 6.8415
```

One filter, four positions, and no new weights. The last line is exactly the same for both pictures. It's not "nearly the same after long training". It's the same by construction. These are **group-equivariant** networks ([Cohen and Welling, 2016](https://arxiv.org/abs/1602.07576)).

## Or just show it turned pictures?

[[Data Augmentation|Augmentation]] teaches the same by example. Compare:

| | Augmentation | Built in |
| --- | --- | --- |
| Effort | one line | a special network |
| Holds | roughly, and near the training data | exactly, always |
| Needs | more training | fewer examples |
| If the rule is wrong | easily changed | the network can't learn otherwise |

With much data, augmentation usually suffices. Building it in pays when data is **dear** and the rule is **certain**.

## Where the rule is certain

Nature doesn't care which way you look. The energy of a molecule is the same however it's turned. The **force** on an atom isn't the same: it turns along with it. So networks for molecules have an invariant output for energy and an equivariant one for force.

A simple way to get the first: describe a molecule by **distances** between its atoms, and not by coordinates. Distances don't change when you turn it. Each measured molecule costs hours of computation or work in a laboratory, so a network that needs a tenth of the examples is worth the trouble.

The other rule you know already. The atoms of a molecule have no order, and neither have the friends of a person. A [[Graph Neural Networks|graph network]] gives the same answer in whatever order you list them. That, too, is a symmetry built in. Seen this way, the famous architectures are answers to one question: what may I change without changing the meaning? ([Bronstein and others, 2021](https://arxiv.org/abs/2104.13478))

## Too much of it

A 6 turned by half is a 9. A network that ignores turning can't tell them apart. On X-rays, left and right matter: the heart is on one side. So ask of each symmetry: is it **really** true for my task? Half true is best left to augmentation, with small turns only.

## Practise

<details><summary>You want to recognise cells under a microscope. Is turning a symmetry?</summary>
Yes, there's no up or down. Building it in makes sense, or turning at random by any angle.
</details>

<details><summary>A network should give the centre of an object. Invariant or equivariant?</summary>
Equivariant. If the object moves, the answer must move with it.
</details>

## Key terms

* **Symmetry:** a change that leaves what matters as it is.
* **Invariance:** the output doesn't change.
* **Equivariance:** the output changes in the same way as the input.
