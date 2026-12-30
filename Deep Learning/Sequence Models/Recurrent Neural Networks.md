A **recurrent network** reads a sequence one step at a time, keeping a **hidden state** that summarises what it has seen. The same weights are used at every step.

**You need:** [[The Multilayer Feedforward Network]] and [[Vanishing and Exploding Gradients]].

![The same cell applied at three time steps, passing its hidden state forward.](_figures/unroll.svg)

## A running summary

Read a sentence one word at a time, keeping notes of fixed size. After each word you rewrite the notes using the old notes and the new word. The hidden state is those notes, and the weights are the unchanging habit by which you rewrite them.

## The recurrence

$$h_t = \tanh(W_{xh}x_t + W_{hh}h_{t-1} + b),\qquad y_t = W_{hy}h_t + c$$

```python
import numpy as np
Wxh, Whh, b = np.array([1.0, 0.0]), np.array([[0.5, 0.0], [1.0, 0.0]]), np.zeros(2)

def run(xs):
    h = np.zeros(2)
    for x in xs:
        h = np.tanh(Wxh * x + Whh @ h + b)
        print(f"  x={x}  h={np.round(h, 2)}")
    return h

print("sequence 1, 0, 0"); run([1, 0, 0])
print("sequence 0, 0, 1"); _ = run([0, 0, 1])
```

```output
sequence 1, 0, 0
  x=1  h=[0.76 0.  ]
  x=0  h=[0.36 0.64]
  x=0  h=[0.18 0.35]
sequence 0, 0, 1
  x=0  h=[0. 0.]
  x=0  h=[0. 0.]
  x=1  h=[0.76 0.  ]
```

The same inputs in a different order leave different states, and a signal from long ago fades.

```bench
id: rnn-unroll
title: Unroll a recurrent network
fallback: Change the inputs and weights and watch the hidden state step through the sequence.
```

## Reading the two sequences

With the 1 first, the state after three steps is small and fading, 0.18 and 0.35. With the 1 last, it is a fresh 0.76. So the state records order, and recent inputs more strongly than old ones.

## Why it suits sequences

Any length can be processed with a fixed number of weights, and what was learned at one position applies at every other (Elman, 1990).

## Its limits

* Steps must run **one after another**, so it cannot use parallel hardware well.
* Everything remembered must fit in one fixed-size vector.
* Training struggles to link events far apart ([[Backpropagation Through Time]]).

## Practise

<details><summary>Do the weights depend on the sequence length?</summary>
No.
</details>

## Key terms

* **Hidden state:** the network's running summary.
