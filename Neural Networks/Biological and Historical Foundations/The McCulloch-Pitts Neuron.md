In 1943 McCulloch and Pitts described a neuron as a **logic unit**: add binary inputs, fire if the total reaches a threshold. Networks of such units can compute any logical function.

**You need:** [[Hebbian Learning]] and [[The Perceptron]].

## Why it mattered

It showed that very simple units, wired suitably, can carry out logic. That made it reasonable to ask whether thinking could be computation, and whether such units might be built.

## The unit

Inputs are 0 or 1. Excitatory inputs are counted; in the original model any active **inhibitory** input silences the unit. There is no learning: the wiring is designed by hand.

```python
from itertools import product

def mp(excite, inhibit, threshold):
    return 0 if any(inhibit) else int(sum(excite) >= threshold)

AND = lambda a, b: mp([a, b], [], 2)
OR  = lambda a, b: mp([a, b], [], 1)
NOT = lambda a: mp([], [a], 0)

print("a b  AND OR NOT-a")
for a, b in product((0, 1), repeat=2):
    print(a, b, "", AND(a, b), " ", OR(a, b), "", NOT(a))
```

```output
a b  AND OR NOT-a
0 0  0   0  1
0 1  0   1  1
1 0  0   1  0
1 1  1   1  0
```

## Exclusive or needs two layers

No single unit computes XOR, but a small network does: "a but not b" or "b but not a".

![Two inputs feed two hidden units that each veto one input; an OR unit combines them.](_figures/xor.svg)

```python
def XOR(a, b):
    left = mp([a], [b], 1)        # a and not b
    right = mp([b], [a], 1)       # b and not a
    return OR(left, right)

print([XOR(a, b) for a, b in product((0, 1), repeat=2)])
```

```output
[0, 1, 1, 0]
```

Any truth table can be built this way, one unit per true row and an OR on top.

## Why one unit cannot do XOR

A single unit draws one dividing line: fire on this side, stay silent on the other. XOR needs the two opposite corners of a square to fire, and no single line puts exactly those on one side. Two units each cut off one corner, and a third combines them.

## What came next

* Networks of these units with loops can remember, which links them to finite-state machines.
* The [[The Perceptron|perceptron]] (Rosenblatt, 1958) made the weights **learnable**.
* Logic gates built from transistors are what computers use; the abstraction was influential in early computer design.

Source: McCulloch and Pitts, [A logical calculus of the ideas immanent in nervous activity](https://doi.org/10.1007/BF02478259) (1943).

## Practise

<details><summary>Build "a and b and not c".</summary>
Excitatory a and b with threshold 2, inhibitory c.
</details>

## Key terms

* **Threshold unit:** fires when its input total reaches a set value.
