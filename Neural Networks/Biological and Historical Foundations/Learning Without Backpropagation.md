A network learns by changing its connections. Backpropagation computes each change from a global error; this course looks at networks that are told how to change in other ways.

**You need:** [[The McCulloch-Pitts Neuron]] and [[Backpropagation by Hand]].

## The families

| Signal that drives a change | What a connection needs to know | Example |
| --- | --- | --- |
| correlation | activity at both ends | [[Hebbian Learning]] |
| stored patterns | the patterns, once | [[Hopfield Networks]] |
| data versus the model's own samples | two correlations | [[Boltzmann Machines]] |
| competition | which unit won | [[Self-Organizing Maps]] |
| spike timing | who fired first | [[Spike-Timing-Dependent Plasticity]] |
| error at the output only | local input and output error | [[Extreme Learning Machines]], [[Reservoir Computing and Liquid State Machines]] |

## The question to ask of any rule

What must a single connection know in order to change? The less it needs, the easier the rule is to build in hardware or to imagine in a brain, and usually the weaker it is as a learner.

## Why look for alternatives

Backpropagation needs a backward pass carrying precise errors through the same weights, and stored activations. It is hard to see how a brain would do that, and it costs memory in hardware. It also remains, by a wide margin, the most effective method for deep networks.

## Two signals, side by side

Learn y = x₀ − x₁. The **delta rule** uses the error; the Hebbian rule uses the correlation between input and the wanted output:

```python
import numpy as np
rng = np.random.default_rng(0)
base = rng.normal(size=1000)
X = np.c_[base + 0.3 * rng.normal(size=1000), base + 0.3 * rng.normal(size=1000)]   # correlated inputs
y = X[:, 0] - X[:, 1]

delta, hebb = np.zeros(2), np.zeros(2)
for x, target in zip(X, y):
    delta += 0.1 * (target - delta @ x) * x          # error-driven (Widrow and Hoff, 1960)
    hebb += 0.001 * target * x                       # correlation only

print("delta rule:", np.round(delta, 2), " squared error", round(float(np.mean((X @ delta - y) ** 2)), 4))
print("Hebbian:   ", np.round(hebb, 2), " squared error", round(float(np.mean((X @ hebb - y) ** 2)), 4))
```

```output
delta rule: [ 1. -1.]  squared error 0.0
Hebbian:    [ 0.13 -0.05]  squared error 0.1497
```

Knowing the error finds the answer. Correlation alone gets the signs but not the sizes, because it cannot tell what the other connection is already contributing.

## Reading the two rules

The delta rule reaches exactly (1, −1) with no error. The Hebbian rule stops at (0.13, −0.05): right signs, wrong sizes. An error signal tells each weight what is **still** missing; a correlation does not.

## Also studied

**Feedback alignment** replaces the backward weights with fixed random ones ([Lillicrap and others, 2014](https://arxiv.org/abs/1411.0247)), and Hinton's **forward-forward** method uses two forward passes ([2022](https://arxiv.org/abs/2212.13345)).

## Practise

<details><summary>What makes a rule "local"?</summary>
It uses only quantities available at the connection itself.
</details>

## Key terms

* **Delta rule:** change in proportion to input times output error.
