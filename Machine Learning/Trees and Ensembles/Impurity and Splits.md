A split is good if each side is **purer** than what you started with. Two measures of impurity dominate.

**You need:** [[Decision Trees]] and [[Entropy]].

## What "pure" means

Draw two items at random from a group: Gini is the chance their classes differ. A group that is all one class gives 0, and a half-and-half group gives 0.5.

## Gini and entropy

For class shares pᵢ:

$$\text{Gini} = 1 - \sum_i p_i^2 \qquad \text{Entropy} = -\sum_i p_i\log_2 p_i$$

Both are 0 for a pure group and greatest for an even mix.

```python
import numpy as np
def gini(p):    return float(1 - np.sum(np.array(p) ** 2))
def entropy(p): return float(-sum(q * np.log2(q) for q in p if q > 0)) + 0.0
for p in ([1.0, 0.0], [0.9, 0.1], [0.5, 0.5]):
    print(p, round(gini(p), 3), round(entropy(p), 3))
```

```output
[1.0, 0.0] 0.0 0.0
[0.9, 0.1] 0.18 0.469
[0.5, 0.5] 0.5 1.0
```

## Search a split by hand

Ten customers by age; did they buy?

```python
age = np.array([18, 22, 25, 29, 33, 38, 44, 51, 58, 63])
buy = np.array([0, 0, 0, 1, 1, 1, 1, 0, 1, 0])

def impurity(group, measure):
    p = group.mean()
    return measure([p, 1 - p])

for measure in (gini, entropy):
    parent = impurity(buy, measure)
    gains = []
    for cut in (age[:-1] + age[1:]) / 2:
        left, right = buy[age <= cut], buy[age > cut]
        after = (len(left) * impurity(left, measure) + len(right) * impurity(right, measure)) / len(buy)
        gains.append((float(round(parent - after, 3)), float(cut)))
    print(f"{measure.__name__:8} parent {parent:.3f}  best (gain, age) {max(gains)}")
```

```output
gini     parent 0.500  best (gain, age) (0.214, 27.0)
entropy  parent 1.000  best (gain, age) (0.396, 27.0)
```

Each side's impurity is weighted by its size. The gain in entropy is called **information gain**, and it is the mutual information between the answer to the question and the class.

```bench
id: impurity-splits
title: Find the best cut
fallback: Slide a split point and watch the impurity of each side and the gain.
```

## Reading the split

Before the split Gini is 0.5, an even mix. Cutting at age 27 gives a gain of 0.214, so the weighted impurity of the two sides is 0.286. Entropy picks the same cut with a gain of 0.396 bits.

## Which measure?

They usually choose the same splits; Gini avoids a logarithm. Measures based on misclassification are too blunt for growing trees.

## A bias to know

Features with many distinct values, such as IDs, offer many cuts and can win by chance.



## Seeing the bias

Features that are pure noise, shuffled at random against the same ten labels:

```python
def best_gain(feature, labels):
    parent = impurity(labels, gini)
    gains = []
    for cut in np.unique(feature)[:-1]:                    # cut only between different values
        left, right = labels[feature <= cut], labels[feature > cut]
        gains.append(parent - (len(left) * impurity(left, gini) + len(right) * impurity(right, gini)) / len(labels))
    return max(gains, default=0.0)

r_ = np.random.default_rng(0)
for name, feature in (("2 distinct values", np.arange(10) % 2), ("10 distinct values", np.arange(10))):
    gains = [best_gain(r_.permutation(feature), buy) for _ in range(2000)]
    print(f"a random feature with {name}: average best gain {np.mean(gains):.3f}")
```

```output
a random feature with 2 distinct values: average best gain 0.055
a random feature with 10 distinct values: average best gain 0.151
```

Neither feature knows anything, yet the one with more distinct values finds a much bigger "gain", because it can try more cuts. This is why importance scores from trees can rank ID-like columns highly. Judge a feature on data the tree did not use ([[Cross-Validation]]).

## Practise

<details><summary>Gini of a group split 3 to 1?</summary>
1 − 0.75² − 0.25² = 0.375.
</details>

## Key terms

* **Impurity:** how mixed a group is.
* **Information gain:** the drop in entropy from a split.
