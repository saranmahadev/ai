**Features** are the measurable facts a model looks at, and a **label** is the answer it is asked to predict. Describing each example as a list of features, its **feature vector**, turns a messy real thing into a point that can be compared with other points.

**You need:** [[Data as Raw Material]].

## Describe, then name

To tell an apple from an orange over the phone you might say "reddish, smooth, about 150 grams". Each fact is a feature, and "apple" is the label. Training examples are pairs: features plus the right label.

| Example | Features (inputs) | Label (answer) |
| --- | --- | --- |
| A fruit | redness, bumpiness, weight | apple or orange |
| An email | words, sender, time sent | spam or not spam |
| A house | size, bedrooms, location | sale price |
| A customer | months subscribed, support calls | left or stayed |

## Examples as points

With two features, every fruit is a point on a plane, and similar fruit land near each other. A very simple classifier finds the **centre** of each group and gives a new fruit the label of the nearer centre.

![Apples cluster at high redness and low bumpiness, oranges at low redness and high bumpiness. A new fruit lies close to the oranges.](_figures/feature-space.svg)

```python
from math import dist

apples  = [(0.80, 0.25), (0.70, 0.35), (0.66, 0.30)]   # (redness, bumpiness)
oranges = [(0.30, 0.72), (0.40, 0.62), (0.35, 0.76)]

def centre(points):
    return tuple(sum(values) / len(values) for values in zip(*points))

centres = {"apple": centre(apples), "orange": centre(oranges)}
new_fruit = (0.40, 0.65)
for label, c in centres.items():
    print(f"{label:6} centre ({c[0]:.2f}, {c[1]:.2f})  distance {dist(new_fruit, c):.2f}")
print("prediction:", min(centres, key=lambda k: dist(new_fruit, centres[k])))
```

```output
apple  centre (0.72, 0.30)  distance 0.47
orange centre (0.35, 0.70)  distance 0.07
prediction: orange
```

The same code works with 3 features or 3,000: the points just live in more dimensions.

## Reading the distances

The new fruit is 0.07 from the orange centre and 0.47 from the apple centre, so it is called an orange. The distances also hint at confidence: had they been nearly equal, the answer would be close to a coin toss.

## Scale matters

Distance treats every number alike, so a feature measured in large units can drown the rest. Here redness separates the fruit, and weight (in grams) hardly does:

```python
apple, orange = (0.72, 150), (0.35, 170)      # (redness, weight in g)
new = (0.70, 166)                             # very red, a little heavy

def nearest(a, o, x):
    return "apple" if dist(x, a) < dist(x, o) else "orange"

print("raw units:", nearest(apple, orange, new))

def scale(p):                                  # weight: 100-250 g becomes 0-1
    return (p[0], (p[1] - 100) / 150)

print("rescaled: ", nearest(scale(apple), scale(orange), scale(new)))
```

```output
raw units: orange
rescaled:  apple
```

In grams, the weight gaps (16 g and 4 g) swamp the colour gaps, which are all smaller than 1. Rescaling features to similar ranges puts them on equal terms.

## Good and bad features

A good feature differs between the labels. A useless one varies at random, and giving a model many useless features invites it to find patterns that are not there.

```bench
id: feature-picker
title: Which features separate apples from oranges?
fallback: A scatter plot of 90 fruits on any two of four features (redness, bumpiness, weight, seeds). A simple classifier reports how many fruits land on the correct side of the dividing line.
```

**Try this**

1. Start with **weight** against **seeds**. Do the two colours overlap?
2. Switch to **redness** against **bumpiness**. What changed?
3. Find a pair that gets above 95%, and one that gets below 65%.

**What you should notice:** with weight and seeds only about 63% of fruits come out right, while redness with bumpiness reaches about 98%. The method and the fruit are the same. Only the features changed.

Choosing and building features by hand is **feature engineering**. It still matters greatly for tables of data. For images, sound and text, [[Deep Learning]] largely learns the features itself from the raw numbers.

## Where labels come from

Labels cost effort: people tagging pictures, or the world supplying the answer later (did the customer leave?). They can be wrong, and some "answers" are only stand-ins: "was arrested" is not the same as "committed a crime".

## Quick check

<details><summary>You predict whether a patient has a disease, and one feature is "was prescribed the drug for it". What is wrong?</summary>
That fact follows the diagnosis, so it leaks the answer. The model would look excellent in testing and be useless for undiagnosed patients.
</details>

<details><summary>Height is in metres and income in pounds. What happens to a nearest-centre classifier?</summary>
Income differences are thousands of times larger numerically, so height is effectively ignored unless the features are rescaled.
</details>

## Key terms

* **Feature:** a measurable fact about an example that the model uses as input.
* **Label:** the correct answer for an example.
* **Feature vector:** the list of an example's feature values.
* **Feature engineering:** designing useful features by hand.
