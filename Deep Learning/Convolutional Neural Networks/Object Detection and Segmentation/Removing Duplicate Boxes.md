Most detectors look at thousands of places in a picture, and several neighbouring places notice the same cat. **Non-maximum suppression** keeps the best box for each object and throws away its echoes.

**You need:** [[Box Overlap (IoU)]].

## The rule

1. Take the box with the highest score and keep it.
2. Delete every remaining box that overlaps it too much.
3. Repeat with what is left.

```python
def iou(a, b):
    w = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    h = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    area = lambda r: (r[2] - r[0]) * (r[3] - r[1])
    return w * h / (area(a) + area(b) - w * h)

def suppress(boxes, limit):
    kept = []
    for box, score in sorted(boxes, key=lambda b: -b[1]):
        if all(iou(box, k) < limit for k, _ in kept):
            kept.append((box, score))
    return kept

cat = [((10, 10, 50, 50), 0.9), ((12, 11, 52, 49), 0.8), ((8, 12, 47, 52), 0.6)]
dog = [((60, 60, 90, 90), 0.7)]
print("before:", [s for _, s in cat + dog])
print("after: ", [s for _, s in suppress(cat + dog, 0.5)])
```

```output
before: [0.9, 0.8, 0.6, 0.7]
after:  [0.9, 0.7]
```

Three boxes on the cat become one. The dog's box overlaps nothing and is untouched, even though its score is lower than that of a deleted cat box. The rule is about **overlap**, not about score alone.

It is run for each class separately, so that a person's box does not delete the bicycle they are riding.

## When two objects really do overlap

The rule cannot tell an echo from a second object. Here are two people standing close together, each found once, plus one echo of the first:

```python
people = [((0, 0, 40, 100), 0.95), ((3, 1, 43, 99), 0.85), ((16, 0, 56, 100), 0.80)]
print("overlap of the two real people:", round(iou(people[0][0], people[2][0]), 2))
for limit in (0.3, 0.5, 0.9):
    print(f"limit {limit}: keeps {[s for _, s in suppress(people, limit)]}")
```

```output
overlap of the two real people: 0.43
limit 0.3: keeps [0.95]
limit 0.5: keeps [0.95, 0.8]
limit 0.9: keeps [0.95, 0.85, 0.8]
```

At 0.5 the answer is right: both people, no echo. At 0.3 the second person is deleted. At 0.9 the echo survives and you count three people.

There is no limit that is right for all pictures. In a crowd real people overlap by more than echoes do elsewhere, and something has to be wrong. So when a detector undercounts crowds, look here before retraining anything: the network may have found everybody.

## Ways round it

* **Lower the score instead of deleting.** [Soft-NMS](https://arxiv.org/abs/1704.04503) (2017) reduces the score of an overlapping box according to how much it overlaps, so that a strong second person can survive.
* **Do without it.** Some detectors are trained to produce one box per object in the first place, described in [[Three Families of Detectors]].

It also takes time of its own, and that time grows with the number of boxes. On a small device, a busy scene can be slower than an empty one for this reason alone.

## Practise

<details><summary>A detector misses every second bottle on a packed shelf. What would you try first?</summary>
Raise the overlap limit, and look at the boxes before suppression. If the missing bottles are there, the network is fine.
</details>

<details><summary>Why sort by score first?</summary>
So that the box kept for each object is the most confident one; the order decides who deletes whom.
</details>

## Key terms

* **Non-maximum suppression:** keeping the best-scored box and removing those that overlap it too much.
