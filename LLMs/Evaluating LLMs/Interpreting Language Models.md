A model's answers show **what** it does. **Interpretability** looks at its internal numbers to ask **how**, and whether something is going on that the answers do not show.

**You need:** [[Adversarial and Jailbreak Evaluation]] and [[Mechanistic Interpretability]].

## Why single neurons disappoint

One would hope each neuron stood for one idea. Usually a neuron fires for several unrelated things. A leading explanation is **superposition**: the model has more concepts to represent than it has neurons, so it stores each concept as a **direction** across many neurons, and the directions overlap ([Toy Models of Superposition](https://arxiv.org/abs/2209.10652)). This works because only a few concepts are present at any moment.

## Sparse autoencoders

To undo the overlap, train a second small network that rewrites each internal vector using **many** candidate directions while using only **a few at a time**. The penalty on how many are active is what forces each direction to mean one thing.

Here eight hidden concepts are packed into four numbers. The autoencoder sees only the four.

```python
import numpy as np
rng = np.random.default_rng(1)

concepts = rng.normal(size=(8, 4))
concepts /= np.linalg.norm(concepts, axis=1, keepdims=True)
active = (rng.random((20000, 8)) < 0.08) * rng.uniform(0.5, 1.5, (20000, 8))
X = active @ concepts                                        # what the "model" stores

D = rng.normal(size=(16, 4)); D /= np.linalg.norm(D, axis=1, keepdims=True)
b = np.zeros(16)
for step in range(6000):
    x = X[rng.integers(0, len(X), 256)]
    f = np.maximum(x @ D.T + b, 0)                           # which directions are on
    err = f @ D - x
    g = (err @ D.T + 0.03) * (f > 0)                         # 0.03 = price of switching one on
    D -= 0.05 * (f.T @ err + g.T @ x) / 256
    b -= 0.05 * g.mean(0)
    D /= np.linalg.norm(D, axis=1, keepdims=True)

best = (concepts @ D.T).max(1)                               # closest learned direction per concept
print("best match for each hidden concept (1.00 = same direction):")
print(best.round(2))
print(f"directions active per input: {(np.maximum(X @ D.T + b, 0) > 0).sum(1).mean():.1f} of 16")
```

```output
best match for each hidden concept (1.00 = same direction):
[1.   0.91 0.89 0.84 0.68 0.76 0.74 0.6 ]
directions active per input: 1.7 of 16
```

## Reading the matches

Compare the numbers with 1.00. A concept near 1.00 was recovered; a lower one was blurred together with others. Recovery is rarely complete, even in this toy where the truth is known. On a real model nobody knows the true list, so a learned direction's meaning is a **hypothesis**, usually read off from the inputs that activate it most ([Cunningham and others, 2023](https://arxiv.org/abs/2309.08600)).

## Test by steering

The stronger test is to change the direction and watch the behaviour, as in [[Mechanistic Interpretability]]. If adding a "formal tone" direction makes replies more formal, that is evidence the direction does something. Reading alone is not.

## What it can and cannot do today

| Useful for | Not yet able to |
| --- | --- |
| finding why a particular failure happens | explain a whole large model |
| spotting unintended features, such as a shortcut | prove that a behaviour is absent |
| monitoring for a known internal signal | guarantee the signal survives further training |

A **probe** ([[Probing Representations]]) showing that information is present does not show the model **uses** it.

## Practise

<details><summary>Why can one neuron respond to unrelated things?</summary>
Concepts are stored as overlapping directions, so one neuron takes part in several.
</details>

<details><summary>A learned direction fires mostly on legal text. What would you test before calling it "legal language"?</summary>
Look for activations outside law and legal text it misses, then steer it and see whether outputs change as predicted.
</details>

## Key terms

* **Superposition:** representing more concepts than there are neurons, as overlapping directions.
* **Sparse autoencoder:** a network that rewrites activations as a few directions chosen from many.
