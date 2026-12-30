The **dot product** multiplies matching components and adds them, turning two vectors into one number. It measures how much they agree, and it is the core operation of a neural network.

**You need:** [[Vector Operations]], [[Norms and Distance]] and [[Sums and Products]].

## Two descriptions of one number

a · b = a₁b₁ + … + aₙbₙ = ‖a‖ ‖b‖ cos θ

For a = (2, 3) and b = (4, −1): 8 − 3 = 5. Positive means they point broadly the same way, zero means at right angles (**orthogonal**), negative means broadly opposite. And a · a = ‖a‖².

## Why the two agree

The third side of the triangle formed by a and b is a − b. Expanding its squared length with the algebraic rules:

‖a − b‖² = ‖a‖² + ‖b‖² − 2 a · b

The law of cosines from geometry says:

‖a − b‖² = ‖a‖² + ‖b‖² − 2 ‖a‖ ‖b‖ cos θ

Comparing them gives a · b = ‖a‖ ‖b‖ cos θ. In particular |a · b| ≤ ‖a‖ ‖b‖, the **Cauchy–Schwarz inequality**.

```python
import numpy as np
a, b = np.array([2, 3]), np.array([4, -1])
theta = np.arctan2(3, 2) - np.arctan2(-1, 4)
print(a @ b, round(float(np.linalg.norm(a) * np.linalg.norm(b) * np.cos(theta)), 6))
```

```output
5 5.0
```

## A shared-taste score

Rate two people's liking for action, romance and comedy. Multiply their scores genre by genre and add. Genres both like push the total up; one liking what the other dislikes pulls it down.

## Drag it

```bench
id: dot-product
title: Dot product playground
fallback: Two vectors can be dragged or set with sliders; the bench shows their dot product, the angle between them and the shadow of one on the other.
```

**Try this**

1. Press "Perpendicular". What is the dot product?
2. Keep the angle fixed and lengthen one vector.
3. Find two long vectors with a smaller dot product than two short ones.

**What you should notice:** the number mixes length and angle. To compare angle alone, use [[Cosine Similarity]].

## A neuron

A weighted sum of inputs is a dot product: w · x + b. It is large when the input points the way the weights do, so w acts as a pattern being looked for.

```python
pattern = np.array([1, 1, -1, -1])         # "bright left, dark right"
for name, x in [("match", [1, 1, 0, 0]), ("flat", [1, 1, 1, 1]), ("opposite", [0, 0, 1, 1])]:
    print(f"{name:9}", pattern @ np.array(x))
```

```output
match     2
flat      0
opposite  -2
```

## Practise

<details><summary>Are (1, 2) and (2, −1) orthogonal?</summary>
Yes: 2 − 2 = 0.
</details>

<details><summary>How large can a · b be if both have length 3?</summary>
9, when they point the same way.
</details>

## Key terms

* **Orthogonal:** dot product zero.
* **Cauchy–Schwarz:** |a · b| is at most the product of the lengths.
