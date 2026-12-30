A forward RNN knows only the past. A **bidirectional** one adds a second pass from the end. **Stacking** puts one recurrent layer on top of another.

**You need:** [[Gated Recurrent Units]] and [[Recurrent Neural Networks]].

## Why the future helps

In "she read the book" the sound of "read" is settled by what surrounds it, and in tagging a word's role often depends on what follows. When the whole sentence is already there, there is no reason to ignore its end.

## Both directions

```python
import numpy as np

def states(xs):
    h, out = 0.0, []
    for x in xs:
        h = float(np.tanh(x + 0.5 * h))
        out.append(round(h, 2))
    return out

for xs in ([1, 0, 0, 0], [1, 0, 0, 2]):
    print(f"inputs {xs}\n  forward  {states(xs)}\n  backward {states(xs[::-1])[::-1]}")
```

```output
inputs [1, 0, 0, 0]
  forward  [0.76, 0.36, 0.18, 0.09]
  backward [0.76, 0.0, 0.0, 0.0]
inputs [1, 0, 0, 2]
  forward  [0.76, 0.36, 0.18, 0.97]
  backward [0.8, 0.22, 0.45, 0.96]
```

Changing the last input leaves every earlier forward state untouched and changes all the backward ones. Each position's output concatenates the two.

This suits tagging and understanding, where the whole input is available. It cannot be used to **generate** text or to forecast, since the future does not yet exist.

## Stacking

Layer two reads layer one's sequence of states. Two to four layers is common; deeper stacks need skip connections.

## Practise

<details><summary>"I went to the bank of the river." Which direction disambiguates "bank"?</summary>
The backward one: the clue comes after.
</details>

## Key terms

* **Bidirectional:** reading the sequence both ways.
