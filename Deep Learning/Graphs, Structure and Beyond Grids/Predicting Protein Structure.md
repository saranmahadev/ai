A protein is a chain of a few hundred links, of 20 kinds. So you can write it as a word, such as MKTAYIAK... In water it folds itself into a definite shape in a split second. The shape decides what it does. How can one get from the word to the shape? The decisive clue came from **evolution**.

**You need:** [[Graph Attention]] and [[Mutual Information]].

## Relatives give it away

The same protein exists in mice, whales and yeast, with slightly different letters. Line up thousands of such relatives, and read **down** the columns.

Suppose links 5 and 60 touch each other in the folded shape, like key and lock. If a mutation makes the key bigger, the protein breaks, unless the lock gets bigger as well. So the survivors show both changes, or neither. Two columns that **change together** are probably neighbours in space, however far apart they are in the chain.

```python
import numpy as np
rng = np.random.default_rng(0)
n, L = 3000, 30
S = rng.integers(0, 4, (n, L))                                   # 3000 relatives, 30 places, 4 kinds of links to keep it small
touching = [(2, 27), (5, 20), (11, 16)]
for i, j in touching:
    keep = rng.random(n) < 0.6
    S[keep, j] = (S[keep, i] + 1) % 4                            # the partner follows, in most of the relatives

def together(i, j):                                              # mutual information of two columns
    P = np.zeros((4, 4)); np.add.at(P, (S[:, i], S[:, j]), 1 / n)
    Q = P.sum(1, keepdims=True) * P.sum(0, keepdims=True)
    return (P[P > 0] * np.log(P[P > 0] / Q[P > 0])).sum()

pairs = sorted(((together(i, j), i, j) for i in range(L) for j in range(i + 1, L)), reverse=True)
for m, i, j in pairs[:5]:
    print(f"places {i:2} and {j:2}: {m:.4f}", "← touching" if (i, j) in touching else "")
```

```output
places 11 and 16: 0.4515 ← touching
places  5 and 20: 0.4478 ← touching
places  2 and 27: 0.4413 ← touching
places 21 and 24: 0.0042
places 18 and 24: 0.0037
```

The three pairs that touch stand out from 435 candidates. If you know enough such pairs, you can fold the chain like a piece of origami.

Real data is messier. If A touches B, and B touches C, then A and C also seem linked. Sorting the direct links from the indirect ones was the great step before networks took over.

## What AlphaFold does

AlphaFold 2 ([Jumper and others, 2021](https://doi.org/10.1038/s41586-021-03819-2)) doesn't calculate this table by hand. It keeps two descriptions, and lets them talk to each other again and again:

* **the relatives,** one row for each;
* **the pairs,** what is known about every two places.

What it finds in the relatives updates the pairs, and the other way round. Among the pairs it uses a rule from geometry. If 1 is near 2, and 2 is near 3, then 1 can't be far from 3. So each pair listens to the **triangles** it belongs to.

At the end, a part that respects turning and moving ([[Equivariance]]) places each link in space.

## It knows when it doesn't know

With each shape comes a score for every link, from 0 to 100, saying how sure it is. That made it useful. Biologists look at the colour, and trust the blue parts. Low scores often mean that the piece **has** no fixed shape, which is worth knowing too.

## What it doesn't tell you

* **One picture of something that moves.** Many proteins change shape when they work.
* **The effect of a single mutation.** One letter can cause an illness, and the predicted shape hardly changes.
* **Lonely proteins.** Without relatives the clue is missing, and the prediction gets worse.
* **Why it folds,** and how. It recognises patterns, and doesn't simulate the folding.
* **A medicine.** The shape is a beginning. Finding something that fits, works, and does no harm still takes years.

Since then the circle has widened: to proteins together with DNA, metal atoms and possible medicines ([AlphaFold 3, 2024](https://doi.org/10.1038/s41586-024-07487-w)). And it has been turned round: **designing** a chain that will fold into a shape you want.

## What we can learn from it

It wasn't "a big network and lots of data". There were about 170,000 known shapes, which isn't much. What made the difference was knowledge built into the design: evolution, triangles, geometry. Where data is scarce, that is still the way.

## Practise

<details><summary>Two columns never change at all. Do they touch?</summary>
You can't tell. Where nothing varies, there's no information about what goes with what. Such places are usually important for some reason.
</details>

<details><summary>Why are thousands of relatives needed?</summary>
With 20 kinds of links there are 400 combinations for each pair. With few relatives, chance alone produces links that look strong.
</details>

## Key terms

* **Multiple sequence alignment:** the relatives of a protein, written under each other.
* **Co-evolution:** places that change together because they depend on each other.
* **Confidence score:** how sure the model is of the position of each link.
