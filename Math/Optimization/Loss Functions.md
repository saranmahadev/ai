A **loss function** turns "how wrong is the model?" into one number. Training means making it small, so the choice of loss is a choice of what you care about.

**You need:** [[Functions]], [[Rounding, Absolute Value and Modulo]] and [[Norms and Distance]].

## For numbers

With error e = prediction − truth:

| Loss | Formula | Character |
| --- | --- | --- |
| squared | e² | punishes large errors heavily |
| absolute | \|e\| | treats all errors in proportion |
| Huber | e²/2 if small, else linear | smooth near zero, tolerant of outliers |

```python
import numpy as np
e = np.array([0.1, -0.2, 0.3, 8.0])          # one wild error
huber = np.where(np.abs(e) <= 1, e ** 2 / 2, np.abs(e) - 0.5)
print(round(float((e ** 2).mean()), 3), round(float(np.abs(e).mean()), 3), round(float(huber.mean()), 3))
print("share of squared loss from the outlier", round(float(64 / (e ** 2).sum()), 3))
```

```output
16.035 2.15 1.893
share of squared loss from the outlier 0.998
```

## What each one predicts

The single best guess c for a set of values depends on the loss: squared error picks the **mean**, absolute error the **median**.

```python
data = np.array([1.0, 2, 3, 4, 40])
grid = np.arange(0, 4001) / 100
print(grid[np.argmin([np.mean((data - c) ** 2) for c in grid])], data.mean())
print(grid[np.argmin([np.mean(np.abs(data - c)) for c in grid])], np.median(data))
```

```output
10.0 10.0
3.0 3.0
```

## For classes

Accuracy cannot be followed downhill ([[Continuity]]), so we use **cross-entropy**, or **hinge** loss max(0, 1 − y·score) for margin classifiers. See [[Cross-Entropy]].

## Reading the outlier

One bad point supplies 99.8% of the squared loss. A model minimising it will bend everything to reduce that single error. With absolute or Huber loss the same point has a say in proportion.

## Where losses come from

Each corresponds to an assumption about noise ([[Maximum Likelihood]]).

## The loss is not the goal

A model minimises exactly what you wrote. If false negatives cost more, weight them more. If the measure you report differs from the loss you train on, check both.

## Practise

<details><summary>Sensor readings include occasional junk. Which loss?</summary>
Huber or absolute error.
</details>

## Key terms

* **Loss:** the penalty for a prediction.
* **Empirical risk:** the average loss over the training data.
