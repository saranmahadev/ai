Adam treats a layer's weights as thousands of separate numbers. **Muon** treats them as what they are, a **matrix**, and makes sure that an update pushes in many directions instead of a favoured few.

**You need:** [[Adam, Step by Step]], [[SVD and PCA]] and [[Orthogonality and Projection]].

## What is wrong with the usual update

A layer's weight matrix turns one vector into another. Its update is a matrix too, and like any matrix it can be broken into separate directions, each with a strength: its **singular values**.

In practice those strengths are wildly unequal. A few directions, the ones the current data pushes on hardest, are huge, and all the others are faint. The update is nearly "flat". Faint directions may still carry something worth learning, such as a rare word or an unusual pattern, and they barely move.

## The idea: make every direction count the same

Take the running average of gradients, as momentum does. Then replace it with the nearest matrix whose singular values are **all 1**. The directions stay, the strengths are evened out.

An exact answer needs an SVD at every step, which is slow on a graphics card. But there is a trick using only multiplication, which graphics cards love. For a single number x between 0 and √3, repeat x ← 1.5x − 0.5x³ and it goes to 1. The same formula on a matrix does this to **every singular value at once**:

```python
import numpy as np
r = np.random.default_rng(0)

U, _ = np.linalg.qr(r.normal(size=(6, 6)))
V, _ = np.linalg.qr(r.normal(size=(6, 6)))
update = U @ np.diag([10.0, 3.0, 1.0, 0.5, 0.3, 0.2]) @ V.T          # a few strong directions, several faint

strengths = lambda M: np.round(np.linalg.svd(M, compute_uv=False), 2).tolist()
print("before        ", strengths(update))

X = update / np.linalg.norm(update)                                  # scale so every strength is below 1
for i in range(1, 11):
    X = 1.5 * X - 0.5 * X @ X.T @ X
    if i in (3, 6, 10):
        print(f"after {i:2} rounds ", strengths(X))
```

```output
before         [10.0, 3.0, 1.0, 0.5, 0.3, 0.2]
after  3 rounds  [1.0, 0.78, 0.31, 0.16, 0.1, 0.06]
after  6 rounds  [1.0, 1.0, 0.82, 0.5, 0.32, 0.21]
after 10 rounds  [1.0, 1.0, 1.0, 1.0, 0.96, 0.83]
```

The strongest directions reach 1 first and stay there; the faint ones catch up. Real implementations use a slightly different formula that gets close to 1 in about five rounds and does not insist on hitting it exactly.

So Muon's step is: **momentum, even out, step.** The name stands for *momentum orthogonalized by Newton–Schulz*, the last being the name of that repeated formula.

## The same thought as Adam's

Adam evens out the **numbers**: each weight moves by about the same amount. Muon evens out the **directions** of the matrix. Both stop the loudest part of the gradient from taking the whole step.

## Does it help?

Keller Jordan and others introduced it in [2024](https://kellerjordan.github.io/posts/muon/), setting speed records for training small models. The open question was whether it would last at scale. In 2025 a team at Moonshot AI [reported](https://arxiv.org/abs/2502.16982) that, with weight decay added and the step size adjusted for each matrix, it reached the same loss as AdamW with about half the computation. They then used a variant to train [Kimi K2](https://arxiv.org/abs/2507.20534), a model with a trillion parameters.

"Half the computation" is their measurement, in their setting. Treat it as a reason to try it, not as a promise.

## Where it does not apply

* **Only matrices in the hidden layers.** Biases and normalisation scales are not matrices, and embedding tables behave more like a list of separate rows. Those are still trained with AdamW, so a "Muon run" always uses two optimisers.
* **Extra work per step.** The repeated multiplications cost time. On large batches that is small beside computing the gradient; on tiny models it may not be.
* **Matrices split over several machines** must be brought together before they can be evened out, which complicates [[Model and Pipeline Parallelism|large-scale training]].

If AdamW trains your model in an hour, keep AdamW.

## Practise

<details><summary>An update has singular values 10, 0.1 and 0.1. What does Muon make of them, and what does plain momentum do?</summary>
Muon brings all three near 1, so the weak directions get a real step. Momentum applies them as they are, and the first direction takes nearly all the movement.
</details>

<details><summary>Why not use this for a bias vector?</summary>
A vector has only one direction and one strength. There is nothing to even out.
</details>

## Key terms

* **Singular values:** the strengths of the separate directions a matrix acts in.
* **Orthogonalization:** replacing a matrix by the nearest one whose singular values are all 1.
