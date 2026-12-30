**Hebbian learning** strengthens a connection when the neurons at both ends are active together. It uses only what the synapse can see: no error, no teacher.

**You need:** [[The Biological Neuron]] and [[Vector Operations]].

## The rule

$$\Delta w = \eta\, x\, y$$

where x is the input, y the output and η a small rate. Hebb proposed the idea in *The Organization of Behavior* (1949).

```bench
id: hebb-update
title: Strengthen together
fallback: Change the activity on both sides of a connection and watch its weight grow.
```

## The idea in one line

"Neurons that fire together wire together" is a popular summary, not Hebb's own wording. It captures why the rule needs no teacher: the evidence for strengthening is present at the synapse.

## Its flaw: nothing stops it

Larger w gives larger y, which gives larger Δw:

```python
import numpy as np
rng = np.random.default_rng(0)
C = np.array([[3.0, 1.5], [1.5, 1.0]])                  # two correlated inputs
X = rng.multivariate_normal([0, 0], C, 2000)

w = np.array([0.1, 0.1])
for step, x in enumerate(X, 1):
    w += 0.002 * x * (w @ x)
    if step % 500 == 0:
        print(f"after {step} inputs: size of the weights {np.linalg.norm(w):.1e}")
```

```output
after 500 inputs: size of the weights 5.3e+00
after 1000 inputs: size of the weights 3.3e+02
after 1500 inputs: size of the weights 1.2e+04
after 2000 inputs: size of the weights 5.0e+05
```

## Oja's rule: a brake

Subtract a little of the weight in proportion to y² ([Oja, 1982](https://doi.org/10.1007/BF00275687)):

$$\Delta w = \eta\, y\,(x - y\,w)$$

```python
w = np.array([0.1, 0.1])
for x in np.tile(X, (5, 1)):
    y = w @ x
    w += 0.002 * y * (x - y * w)

top = np.linalg.eigh(np.cov(X.T))[1][:, -1]
top *= np.sign(top[0])
print("learned weights:        ", np.round(w, 2), " length", round(float(np.linalg.norm(w)), 2))
print("first principal component:", np.round(top, 2))
```

```output
learned weights:         [0.88 0.48]  length 1.0
first principal component: [0.88 0.48]
```

The weight vector settles at length 1, pointing along the direction in which the inputs vary most: a single neuron with a local rule performs [[Principal Component Analysis|PCA]]'s first step.

## Reading the two runs

The plain rule's weights grow from 5 to half a million: success feeds success without limit. Oja's extra term shrinks each weight in proportion to the output squared, which balances the growth at length 1, and the direction it finds, [0.88, 0.48], matches PCA.

## Where it leads

Biology shows activity-dependent strengthening (**long-term potentiation**, Bliss and Lømo, 1973) and also timing effects: see [[Spike-Timing-Dependent Plasticity]]. Hopfield's memories are stored by a Hebbian rule: see [[Hopfield Networks]].

## Practise

<details><summary>What can a Hebbian rule not learn on its own?</summary>
To produce a particular wanted output: it has no notion of being wrong.
</details>

## Key terms

* **Local rule:** an update that uses only information available at the connection.
