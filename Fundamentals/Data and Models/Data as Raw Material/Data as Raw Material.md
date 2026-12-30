**Data** is recorded information about the world: measurements, text, images, sound, clicks, transactions. Whatever form it takes, a model can only work with **numbers**, and the way something is turned into numbers decides what a model is able to notice about it.

**You need:** [[Agents and Environments]] and [[State and Representation]].

## Kinds of data

| Kind | Example | As numbers |
| --- | --- | --- |
| **Tabular** | customer records, sensor logs | one row per example, one column per fact |
| **Text** | emails, articles, chats | a sequence of codes for characters or word pieces |
| **Images** | photos, scans | a grid of brightness values, one grid per colour |
| **Audio** | speech, music | many thousands of air-pressure readings per second |
| **Time series** | temperature by the hour | an ordered list of readings |

Data in neat rows and columns is called **structured**. Free-form text, images and audio are **unstructured**. Much of the recent progress in AI comes from getting far better at the unstructured kind.

## Text

A computer already stores every character as a number:

```python
word = "Cat"
print([ord(c) for c in word])
print(list(word.encode("utf-8")), list("é".encode("utf-8")))
```

```output
[67, 97, 116]
[67, 97, 116] [195, 169]
```

Character codes carry no meaning: `C` and `c` get unrelated-looking numbers, and `cat` is no closer to `kitten` than to `car`. So language systems usually give each word, or piece of a word, an ID, and then learn a list of numbers for each ID that does capture similarity.

```python
sentence = "the cat sat on the mat"
vocabulary = {w: i for i, w in enumerate(sorted(set(sentence.split())))}
print(vocabulary)
print([vocabulary[w] for w in sentence.split()])
```

```output
{'cat': 0, 'mat': 1, 'on': 2, 'sat': 3, 'the': 4}
[4, 0, 3, 2, 4, 1]
```

## Images

A grey picture is a grid of brightness values, commonly from 0 (black) to 255 (white). A colour picture is three such grids: red, green and blue.

![A five by five picture of a plus sign, shown beside the grid of numbers that stores it.](_figures/image-numbers.svg)

```python
image = [[0,   0, 255,   0, 0],
         [0,   0, 255,   0, 0],
         [255, 255, 255, 255, 255],
         [0,   0, 255,   0, 0],
         [0,   0, 255,   0, 0]]
flat = [p for row in image for p in row]
print(len(flat), "numbers; bright pixels:", sum(p > 128 for p in flat))
print("a 1000 x 1000 colour photo:", f"{1000 * 1000 * 3:,}", "numbers")
```

```output
25 numbers; bright pixels: 9
a 1000 x 1000 colour photo: 3,000,000 numbers
```

Flattening the grid into one long list loses the fact that some pixels are neighbours. Networks designed for images keep the grid for exactly that reason.

## Categories

A category such as a city has no natural order. Numbering London 1, Paris 2 and Tokyo 3 would claim that Paris sits between the other two. The usual fix is **one-hot** coding: one yes/no column per category.

```python
cities = ["London", "Paris", "Tokyo"]
def one_hot(city):
    return [int(city == c) for c in cities]

for city in ["Tokyo", "London"]:
    print(city, one_hot(city))
```

```output
Tokyo [0, 0, 1]
London [1, 0, 0]
```

## Why one-hot works

With one column per city, every pair of cities is equally far apart, which is the honest starting point when you know of no order. A model can then learn a separate effect for each.

## What conversion loses

Every encoding keeps some things and drops others. A photo keeps brightness and drops what was outside the frame. A star rating keeps a number and drops the reason. Ask of any dataset: *what did the recording leave out?* A model cannot learn what was never written down.

The next lesson, [[Where Data Goes Wrong]], covers the ways data misleads even when the numbers look fine.

## Quick check

<details><summary>How many numbers is a 28 × 28 grey image?</summary>
28 × 28 = 784.
</details>

<details><summary>Why not code the colours red, green and blue as 1, 2 and 3?</summary>
The numbers would suggest an order and distances that do not exist, such as blue being "more" than red. One-hot coding avoids that.
</details>

## Key terms

* **Data:** recorded information about the world.
* **Token:** a word or piece of a word treated as one unit of text.
* **Pixel:** one brightness value in an image grid.
* **One-hot coding:** representing a category as a row of zeros with a single one.
