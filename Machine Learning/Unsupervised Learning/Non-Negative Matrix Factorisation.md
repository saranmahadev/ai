Describe faces with PCA, and the building blocks look like ghosts: whole faces with light and dark patches, some added, some **subtracted**. You can't point to a nose. Forbid subtraction, and something lovely happens. The building blocks turn into parts.

**You need:** [[Low-Rank Approximation and Matrix Factorisation]] and [[Dimensionality Reduction in Practice]].

## Only adding

A picture has no negative ink. A text has no word minus three times. A customer buys no −2 loaves. For data like that, demand that everything in the description is zero or more:

$$X \approx W H, \qquad W \ge 0,\; H \ge 0$$

Each row of H is a **part**. Each row of W says how much of each part goes into one example. Since nothing can be taken away again, a part may contain only what really belongs in. That forces the parts to be small and separate ([Lee and Seung, 1999](https://doi.org/10.1038/44565)).

## Two rules, taken in turns

Start with random positive numbers, and improve W and H by turns:

$$H \leftarrow H \cdot \frac{W^{\mathsf T} X}{W^{\mathsf T} W H} \qquad W \leftarrow W \cdot \frac{X H^{\mathsf T}}{W H H^{\mathsf T}}$$

Every entry is **multiplied** by a ratio: more than 1 where the model is too low, and less where it's too high. Multiplying a positive number by a positive ratio never makes it negative. So the rule keeps itself.

```python
import numpy as np
rng = np.random.default_rng(0)
parts = np.zeros((3, 5, 5))                                    # three parts of a tiny picture
parts[0, 0, :] = 1; parts[1, :, 2] = 1; parts[2, 4, :] = 1     # a bar on top, a post, a bar below
X = np.clip(rng.exponential(1, (300, 3)) * (rng.random((300, 3)) < 0.6), 0, 3) @ parts.reshape(3, 25)
X += rng.uniform(0, 0.05, X.shape)

W, H = rng.random((300, 3)), rng.random((3, 25))
for _ in range(500):
    H *= (W.T @ X) / (W.T @ W @ H + 1e-9)
    W *= (X @ H.T) / (W @ H @ H.T + 1e-9)

V = np.linalg.svd(X, full_matrices=False)[2][:3]
show = lambda row: ["".join("#" if v > 0.4 else "-" if v < -0.4 else "." for v in r) for r in (row / np.abs(row).max()).reshape(5, 5)]
for name, M in (("only adding", H), ("with subtracting (SVD)", V)):
    print(name)
    for lines in zip(*(show(r) for r in M)):
        print("   ", "   ".join(lines))
```

```output
only adding
    #####   .....   ..#..
    .....   .....   ..#..
    .....   .....   ..#..
    .....   .....   ..#..
    .....   #####   ..#..
with subtracting (SVD)
    -----   #####   --.--
    ..-..   .....   ..#..
    ..-..   .....   ..#..
    ..-..   .....   ..#..
    -----   -----   --#--
```

Above, each piece is one true part: a bar or a post. Below, the pieces are mixtures with pluses and minuses. Both describe the data about equally well. Only one can be read.

## Where it shines

* **Texts.** Rows are documents, columns are words. The parts are groups of words that turn up together, in other words themes. A document is some of this theme and some of that ([[Topic Models]]).
* **Sound.** A spectrogram is never negative. The parts are single notes, and W says when each is played.
* **Shopping.** The parts are typical baskets.
* **Genes.** The parts are groups that are active together in a cell.

## What to watch

* **You choose how many.** Too few, and parts are glued together. Too many, and they shatter. Try several numbers, and look at the parts.
* **The start matters.** There is no single best answer, and another start can give other parts. Run it several times, and trust what comes back.
* **Scale is open.** Double a part and halve its amounts, and the product is the same. Bring the parts to equal size before you compare amounts.
* **Negative data.** If values below zero mean something, such as profit and loss, this is the wrong tool.
* **It isn't always parts.** If all your pictures are shifted or lit differently, you get blurred pieces again.

## Practise

<details><summary>PCA with 3 components reconstructs better than this with 3 parts. Why use it at all?</summary>
PCA gives the smallest possible error. But you can't name what it finds. If people have to understand the parts, a slightly larger error is a fair price.
</details>

<details><summary>Why can an entry that has become exactly 0 never recover?</summary>
The rule multiplies, and 0 times anything is 0. So never start with zeros.
</details>

## Key terms

* **Non-negative matrix factorisation (NMF):** describing data as sums of parts, with no negative amounts.
* **Multiplicative update:** improving a number by multiplying it with a ratio, so that it stays positive.
