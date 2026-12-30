The less likely an event, the more you learn when it happens. Information theory measures that **surprise** in **bits**.

**You need:** [[Logarithms]] and [[Probability Rules]].

## What a measure of surprise should do

1. A certain event carries none.
2. Rarer events carry more.
3. Two independent events together carry the sum of both.

Independent probabilities multiply, and we want surprises to add, so the measure must be a logarithm:

$$I(x) = -\log_2 p(x)$$

```python
from math import log2, log
for p in (1, 0.5, 0.25, 0.01, 1e-6):
    print(p, round(-log2(p), 3) + 0.0)
```

```output
1 0.0
0.5 1.0
0.25 2.0
0.01 6.644
1e-06 19.932
```

## Guess the card

Told a card is red, you learn little: it halves the possibilities, one bit. Told it is the queen of spades, you learn much: one in 52, about 5.7 bits.

## What a bit is

One bit is the information in a fair yes/no answer. Picking one of 8 equally likely items takes 3 such questions, and −log₂(1/8) = 3. With natural logarithms the unit is the **nat**, about 1.443 bits; code libraries usually use nats.

```python
print(round(1 / log(2), 4), round(-log(1 / 8), 4), round(-log2(1 / 8), 4))
```

```output
1.4427 2.0794 3.0
```

## Surprise adds

```python
print(round(-log2(0.5 * 0.01), 4), round(-log2(0.5) - log2(0.01), 4))
```

```output
7.6439 7.6439
```

A language model is judged on exactly this: the surprise, under the model, of each next word.

## Surprise is not meaning

A random string is maximally surprising and says nothing useful. Claude Shannon's 1948 theory deliberately measures how unpredictable a message is, not what it means.

## Practise

<details><summary>How many bits is one card drawn from 52?</summary>
log₂ 52 ≈ 5.7.
</details>

## Key terms

* **Surprise:** minus the log of the probability.
* **Bit:** the information in one fair yes/no choice.
