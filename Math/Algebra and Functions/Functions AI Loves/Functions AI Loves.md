A handful of functions appear in almost every neural network: **sigmoid**, **tanh**, **ReLU** and their relatives. Their job is to bend. Without a non-linear step between them, any number of layers collapses into one straight-line function.

**You need:** [[Graphs and Transformations]], [[Exponential and Logarithmic Functions]] and [[Composition and Inverses]].

## The shapes

![Four small graphs: sigmoid rising from 0 to 1, tanh from minus 1 to 1, ReLU flat then straight, and softplus a smooth version of ReLU.](_figures/activations.svg)

| Function | Formula | Output | Typical job |
| --- | --- | --- | --- |
| sigmoid | 1/(1 + e⁻ˣ) | 0 to 1 | a probability for yes/no; a gate |
| tanh | (eˣ − e⁻ˣ)/(eˣ + e⁻ˣ) | −1 to 1 | a value centred on zero |
| ReLU | max(0, x) | 0 upwards | the default inside many networks |
| leaky ReLU | x if x > 0 else 0.01x | any | ReLU that never goes fully flat |
| softplus | ln(1 + eˣ) | above 0 | a smooth ReLU; keeps a value positive |
| GELU | x·Φ(x) | above about −0.17 | common in Transformers |

In GELU, Φ(x) is the chance that a standard normal variable is below x (Hendrycks and Gimpel, 2016).

```python
from math import exp, log, erf, sqrt
functions = {
    "sigmoid": lambda x: 1 / (1 + exp(-x)),
    "tanh": lambda x: (exp(x) - exp(-x)) / (exp(x) + exp(-x)),
    "ReLU": lambda x: max(0.0, x),
    "softplus": lambda x: log(1 + exp(x)),
    "GELU": lambda x: x * 0.5 * (1 + erf(x / sqrt(2))),
}
for name, f in functions.items():
    print(f"{name:8}", "  ".join(f"{f(x):6.3f}" for x in (-2, 0, 2)))
```

```output
sigmoid   0.119   0.500   0.881
tanh     -0.964   0.000   0.964
ReLU      0.000   0.000   2.000
softplus  0.127   0.693   2.127
GELU     -0.046   0.000   1.954
```

## Switches and dimmers

ReLU behaves like a switch that passes a signal unchanged once it is positive. Sigmoid behaves like a dimmer with a floor and a ceiling: push harder near either end and almost nothing changes.

## Slopes matter as much as values

Training adjusts weights using the **slope** of these functions. Where a curve is flat, little is learned.

```python
def slope(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)

for name in ("sigmoid", "tanh", "ReLU"):
    print(f"{name:8}", "  ".join(f"{slope(functions[name], x):.4f}" for x in (0.5, 3, 8)))
```

```output
sigmoid  0.2350  0.0452  0.0003
tanh     0.7864  0.0099  0.0000
ReLU     1.0000  1.0000  1.0000
```

Sigmoid's slope is at most 0.25, and nearly zero far from the middle. Multiplying many such small numbers through many layers makes the signal vanish. ReLU has slope 1 for every positive input, which is a large part of why it made deep networks much easier to train. Its cost: a unit stuck on the negative side gets slope 0 and may stop learning.

[[Why Depth Needs Non-Linearity]] shows what the bend buys, on the smallest problem that needs it.

## Sources

* Dan Hendrycks and Kevin Gimpel, [Gaussian Error Linear Units (GELUs)](https://arxiv.org/abs/1606.08415), 2016.

## Key terms

* **Activation function:** the non-linear function applied inside a network.
* **Saturation:** a region where a function is nearly flat.
