A **GRU** is a simpler gated cell: one state instead of two, and two gates instead of three.

**You need:** [[Long Short-Term Memory]] and [[The Artificial Neuron and Activation Functions]].

## What the update gate does

Each number of the state is a mix of its old value and a proposed new one, and z sets the mix. At z = 0 the old value is copied exactly, which is what carries information and gradient over long stretches.

## The equations

$$z = \sigma(\cdot),\quad r = \sigma(\cdot),\quad \tilde h = \tanh\big(W x + U(r\odot h_{t-1})\big),\quad h_t = (1-z)\odot h_{t-1} + z\odot\tilde h$$

**z** (update) blends old and new; **r** (reset) says how much of the past to use in the proposal. Libraries differ on whether z or 1 − z keeps the old state.

```python
import numpy as np
h_old, h_new = np.array([0.8, -0.5]), np.array([-0.2, 0.9])
for z in (0.0, 0.5, 1.0):
    print(f"z={z}: {np.round((1 - z) * h_old + z * h_new, 2)}")
```

```output
z=0.0: [ 0.8 -0.5]
z=0.5: [0.3 0.2]
z=1.0: [-0.2  0.9]
```

## Cost

```python
def parameters(sets, inputs, hidden):
    return sets * (hidden * (inputs + hidden) + hidden)

for name, sets in (("plain RNN", 1), ("GRU", 3), ("LSTM", 4)):
    print(f"{name:10} {parameters(sets, 256, 512):>10,}")
```

```output
plain RNN     393,728
GRU         1,181,184
LSTM        1,574,912
```

## Reading the two tables

With z = 0 the state is unchanged, with z = 1 replaced, and with 0.5 halfway. The sizes follow from counting weight sets: a plain RNN has one, a GRU three and an LSTM four, hence roughly 0.39, 1.18 and 1.57 million parameters here.

## Which to use

Neither wins everywhere; GRUs are smaller and often as good on modest data ([Chung and others, 2014](https://arxiv.org/abs/1412.3555)). Try both if it matters. Introduced by [Cho and others, 2014](https://arxiv.org/abs/1406.1078).

## Practise

<details><summary>With z = 0, what happens to the input?</summary>
It is ignored: the state is copied.
</details>

## Key terms

* **Update gate:** how much of the state to replace.
