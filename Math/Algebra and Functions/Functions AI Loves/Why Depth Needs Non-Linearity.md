No straight line can compute "exactly one of these two is true". Two ReLU units can. This tiny problem, called **XOR**, shows what a non-linear step between layers makes possible.

**You need:** [[Functions AI Loves]] and [[Linear Functions]].

## Linear layers collapse

Feed one linear function into another and the result is still linear:

w₂(w₁x + b₁) + b₂ = (w₂w₁)x + (w₂b₁ + b₂)

A hundred such layers are one line with a complicated name.

## A problem no line solves

| x₁ | x₂ | XOR |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Suppose y = w₁x₁ + w₂x₂ + b, with "true" meaning above one half. The four rows require b ≤ ½, w₂ + b > ½, w₁ + b > ½ and w₁ + w₂ + b ≤ ½. Adding the middle two gives w₁ + w₂ + 2b > 1. Adding the other two gives w₁ + w₂ + 2b ≤ 1. Both cannot hold.

## Two bends are enough

Let s = x₁ + x₂ and compute y = ReLU(s) − 2·ReLU(s − 1).

```python
relu = lambda z: max(0, z)

for x1, x2 in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    s = x1 + x2
    h1, h2 = relu(s), relu(s - 1)
    print(f"x = ({x1}, {x2})  hidden = ({h1}, {h2})  output = {h1 - 2 * h2}")
```

```output
x = (0, 0)  hidden = (0, 0)  output = 0
x = (0, 1)  hidden = (1, 0)  output = 1
x = (1, 0)  hidden = (1, 0)  output = 1
x = (1, 1)  hidden = (2, 1)  output = 0
```

The first unit counts how many inputs are on. The second switches on only when both are, and is used to cancel. The hidden layer has **re-described** the inputs so that the final linear step can finish the job.

## Fold, then cut

On XOR, the two ON corners sit diagonally, so no single cut separates them. The hidden units move the four points to new places, where one straight cut does. A network learns how to move them.

## The general point

With enough such units, a network with a single hidden layer can approximate any continuous function on a bounded region as closely as you like. These results are called **universal approximation theorems**. They say suitable weights exist, not that training will find them, nor that the network will be small. In practice, adding depth often represents useful functions with far fewer units than adding width.

The history matters too: Minsky and Papert's *Perceptrons* (1969) set out what single-layer networks could not do, and that limit is removed by hidden layers that can be trained. The Deep Learning course takes it from here.

## Practise

<details><summary>Using one ReLU, write max(a, b).</summary>
b + ReLU(a − b).
</details>

<details><summary>Write |x| with two ReLU units.</summary>
ReLU(x) + ReLU(−x).
</details>

## Key terms

* **Hidden layer:** an intermediate computation between input and output.
* **Universal approximation:** wide enough networks can approximate any continuous function on a bounded region.
