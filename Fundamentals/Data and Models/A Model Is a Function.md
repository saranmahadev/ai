A **model** is a function: give it inputs and it returns a prediction. What makes it a model is that the function has adjustable numbers, called **parameters**, and finding good values for them from examples is what learning means.

**You need:** [[Features and Labels]] and [[Data as Raw Material]].

## A machine with dials

Picture a machine with a slot for inputs, a chute for outputs and a few dials. Feed it a house's size and it prints a price. The dials decide how size becomes price. The simplest such machine is a straight line:

```text
price = w × size + b
```

`w` says how much each extra square metre adds, and `b` is the starting amount. With `w` = 2.2 (thousand dollars per m²) and `b` = 35, a 90 m² house comes to 2.2 × 90 + 35 = 233, about $233,000.

## Judging the dials

To compare two settings you need a single number saying how wrong each one is, measured on houses whose price you know. That number is the **loss**.

```python
houses = [(50, 150), (70, 195), (90, 240), (110, 270), (130, 330)]   # (m2, price in $1000s)

def predict(size, w, b):
    return w * size + b

def average_miss(w, b):
    return sum(abs(predict(s, w, b) - p) for s, p in houses) / len(houses)

def mean_squared(w, b):
    return sum((predict(s, w, b) - p) ** 2 for s, p in houses) / len(houses)

for w, b in [(1.0, 100), (2.0, 50), (2.2, 40), (3.0, 0)]:
    print(f"w={w}, b={b:>3}: average miss {average_miss(w, b):5.1f}   squared {mean_squared(w, b):7.1f}")
```

```output
w=1.0, b=100: average miss  47.0   squared  3345.0
w=2.0, b= 50: average miss   7.0   squared   105.0
w=2.2, b= 40: average miss   3.8   squared    33.0
w=3.0, b=  0: average miss  33.0   squared  1665.0
```

There is more than one reasonable loss. **Average miss** treats a $10k error as ten times a $1k error. **Mean squared error** squares each miss, so one large blunder counts far more than several small ones. Which you choose changes which dials count as best.

## Reading the four settings

The third pair, w = 2.2 and b = 40, misses by least on both measures. Learning is this same comparison carried out automatically: try settings, keep what lowers the loss.

## Set them yourself

```bench
id: function-machine
title: A model is a function with dials
fallback: A scatter plot of fourteen houses (size against price) with a line controlled by two sliders, w and b. The page shows the average miss and a price prediction for a new house.
```

**Try this**

1. Change `w` with `b` fixed, then `b` with `w` fixed. What does each do to the line?
2. Get the average miss below $30k by hand, then press **Reveal the best-fitting dials** and compare.
3. Move the new-house slider and follow the arithmetic.

**What you should notice:** even the best dials leave some error. Real prices depend on more than size, and a straight line cannot capture what it was never shown.

## Shape and size

Choosing a model means choosing a **shape** of function before any learning happens.

| Shape | What it can express | Parameters |
| --- | --- | --- |
| Straight line | steady increase or decrease | 2 for one input |
| Decision tree | chains of yes/no questions | the questions and answers |
| Neural network | almost any curve, given enough units | from a handful to billions |

[[Neural Networks]] have a course of their own. A line can never follow a curve, however well its dials are set. A very flexible shape can follow the noise too, memorising its examples instead of the pattern. That tension is the subject of [[Generalization]].

Settings you choose beforehand, such as the shape or the number of units, are called **hyperparameters**, to separate them from the parameters that are learned.

## A model is not a database

A model does not look up stored answers. It computes a new one from its parameters, which is why it can answer for a 93 m² house it never saw, and also why it will cheerfully price a 5,000 m² house far outside anything it learned from.

## Quick check

<details><summary>Two models miss by (10, 10, 10, 10) and (0, 0, 0, 40). Which is better?</summary>
Both average 10. By squared error the first scores 100 and the second 400, so squared error prefers the first. The better choice depends on whether one big miss is worse than several small ones.
</details>

<details><summary>Is the number of layers in a network a parameter?</summary>
No. It is chosen before training, so it is a hyperparameter.
</details>

## Key terms

* **Model:** a function with adjustable numbers that turns inputs into predictions.
* **Parameter:** a number inside the model that is learned from data.
* **Hyperparameter:** a setting chosen before training.
* **Loss:** a number measuring how wrong the predictions are.
