A **scalar** is a single number and a **vector** is an ordered list of numbers. A vector can be pictured as an arrow or used as a description of one thing, such as a house, a picture or a word. Models take vectors in and pass vectors along.

**You need:** [[Coordinates and Distance]] and [[Reading Math Notation]].

## Two views of one object

v = (3, 4) is an arrow from the origin to the point 3 along and 4 up. It is also just two numbers in order. The entries are **components**, and how many there are is the **dimension**.

![An arrow from the origin to the point 3, 4, with its components marked along each axis.](_figures/vector.svg)

The **length** of v is √(3² + 4²) = 5. A vector of length 1 is a **unit vector**.

## Why turn things into vectors

Once two houses, pictures or words are lists of numbers, questions about them become arithmetic: how far apart are they, what lies between them, which way does one differ from another.

## Things as vectors

```python
import numpy as np

house = np.array([90, 3, 12])          # square metres, rooms, age in years
image = np.zeros((28, 28)).reshape(-1) # a 28 x 28 grey picture, unrolled
print(house.shape, house[0], image.shape)
print(float(np.linalg.norm([3, 4])))
```

```output
(3,) 90 (784,)
5.0
```

The order of components is a promise. Swap rooms and age for one house and every comparison with the others becomes nonsense.

## Words and pictures as vectors

A word can be given a list of numbers, learned from text, so that words used alike get similar lists. Nobody assigns meaning to any single component; it lies in how the vectors sit relative to each other. The Deep Learning course shows how such **embeddings** are learned.

## Practise

<details><summary>What is the dimension of a 224 × 224 colour image as one vector?</summary>
224 × 224 × 3 = 150,528.
</details>

## Key terms

* **Vector:** an ordered list of numbers.
* **Component:** one entry of a vector.
* **Dimension:** the number of components.
