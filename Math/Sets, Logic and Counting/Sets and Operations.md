A **set** is a collection of distinct things. A few operations combine sets: union, intersection, difference and complement. Probability uses them to describe events, and data work uses them to describe groups.

**You need:** [[Numbers and Their Kinds]] and [[Reading Math Notation]].

## Membership

A = {1, 2, 3, 4} has four elements. Order and repeats do not matter, so {3, 1, 1, 2} is just {1, 2, 3}. We write 3 ∈ A, and ∅ for the empty set.

A **subset** B ⊂ A contains nothing that A lacks. A set of n elements has 2ⁿ subsets, since each element is in or out.

## Four operations

![Two overlapping circles labelled A and B: the left part is only in A, the overlap is in both, the right part is only in B.](_figures/venn.svg)

| Operation | Symbol | Keeps |
| --- | --- | --- |
| Union | A ∪ B | in A or B or both |
| Intersection | A ∩ B | in both |
| Difference | A \ B | in A, not in B |
| Complement | Aᶜ | everything (in the universe) outside A |

The size of a union must not count the overlap twice: |A ∪ B| = |A| + |B| − |A ∩ B|.

```python
A, B = {1, 2, 3, 4}, {3, 4, 5}
universe = set(range(1, 7))
print(A | B, A & B, A - B, universe - A)
print(len(A | B), len(A) + len(B) - len(A & B))
```

```output
{1, 2, 3, 4, 5} {3, 4} {1, 2} {5, 6}
5 5
```

## Reading the output

With A = {1, 2, 3, 4} and B = {3, 4, 5}, the union holds five elements, not seven, because 3 and 4 are shared. Subtracting the overlap once is all the correction needed for two sets.

## Overlap as a score

How well does a predicted region match the true one? Divide the overlap by the union. This is **intersection over union** (IoU), also called the Jaccard index: 1 for identical sets, 0 for no overlap.

```python
def iou(a, b):
    return len(a & b) / len(a | b)

def box(x, y, size):
    return {(i, j) for i in range(x, x + size) for j in range(y, y + size)}

truth = box(0, 0, 10)
for shift in (0, 2, 5, 10):
    print(f"shifted by {shift:2}: {iou(truth, box(shift, 0, 10)):.2f}")
```

```output
shifted by  0: 1.00
shifted by  2: 0.67
shifted by  5: 0.33
shifted by 10: 0.00
```

A shift of a fifth of the box already costs a third of the score. Object detectors are commonly judged this way.

## Why sets are fast in code

Asking whether an item is in a Python list means looking along it. A set finds it in about constant time, using a hash table. Checking a million words against a list of known words is the difference between seconds and hours.

## Practise

<details><summary>40 people like tea, 30 coffee, 15 both. How many like at least one?</summary>
40 + 30 − 15 = 55.
</details>

<details><summary>If train and test are sets of record ids, what should their intersection be?</summary>
Empty. Anything else is leakage.
</details>

## Key terms

* **Union, intersection:** members of either; members of both.
* **Complement:** everything not in the set.
* **IoU:** size of the overlap divided by size of the union.
