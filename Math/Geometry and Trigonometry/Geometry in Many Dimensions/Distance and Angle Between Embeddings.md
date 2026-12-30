An **embedding** is a list of numbers standing for a word, a picture or a person, placed so that related things are near each other. To compare two, you can ask how **far** apart they are or what **angle** they make, and the two questions can disagree.

**You need:** [[Geometry in Many Dimensions]] and [[Sine, Cosine and the Unit Circle]].

## The angle between two lists

Treat each list as an arrow from the origin. Multiply matching entries and add, then divide by both lengths:

cos θ = (a₁b₁ + … + aₙbₙ) / (length of a × length of b)

1 means the same direction, 0 means at right angles, −1 means opposite.

## They can disagree

Count two words in three documents: a short note, a long report on the same subject and a note on another.

```python
from math import dist, hypot

def cosine(a, b):
    return sum(x * y for x, y in zip(a, b)) / (hypot(*a) * hypot(*b))

#             "goal", "court"
short_sport = (3, 1)
long_sport  = (30, 10)
short_law   = (1, 3)

for name, other in (("long sport", long_sport), ("short law", short_law)):
    print(f"short sport vs {name:10}: distance {dist(short_sport, other):5.1f}  cosine {cosine(short_sport, other):.2f}")
```

```output
short sport vs long sport: distance  28.5  cosine 1.00
short sport vs short law : distance   2.8  cosine 0.60
```

By distance, the sports note is closer to the law note, because both are short. By angle, it matches the long sports report exactly. Cosine ignores length; use it when length is not the point.

## Direction is topic, length is size

A long report and a short note on sport use the same words in similar proportions, so their arrows point the same way. Only their lengths differ.

## Once lengths are 1, they agree

Divide each list by its own length. Then, for two such unit vectors, distance² = 2 − 2 cos θ, so the nearest is always the one with the smallest angle. Many search systems normalise for this reason.

```python
def unit(v): return [x / hypot(*v) for x in v]
a, b = unit(short_sport), unit(short_law)
print(round(dist(a, b) ** 2, 4), round(2 - 2 * cosine(a, b), 4))
```

```output
0.8 0.8
```

## Random directions are nearly at right angles

```python
import random
random.seed(2)
for n in (3, 100, 3000):
    values = [abs(cosine([random.gauss(0, 1) for _ in range(n)], [random.gauss(0, 1) for _ in range(n)])) for _ in range(300)]
    print(f"n={n:4}  typical |cosine| {sum(values) / len(values):.3f}")
```

```output
n=   3  typical |cosine| 0.485
n= 100  typical |cosine| 0.082
n=3000  typical |cosine| 0.015
```

So a space with many dimensions has room for a great number of almost unrelated directions, and a cosine of 0.3 that would be unremarkable in three dimensions is far from chance in three thousand. What counts as "similar" depends on the model that made the embedding, so calibrate on real examples. [[Cosine Similarity]] takes this further.

## Key terms

* **Embedding:** a vector representing an object so that geometry reflects meaning.
* **Unit vector:** a vector of length 1.
