A network predicts a house price of 412,000. Give or take what? It doesn't say. An error bar that is honest must be narrow where there is plenty of data, and wide where there is none. A single network can't do that. Several can.

**You need:** [[Two Kinds of Uncertainty]], [[Early Stopping and Ensembling Deep Nets]] and [[Dropout]].

## Ask five of them

Train the same network five times, from different random starts. Where there's data, they all learn the same curve. Where there's none, nothing holds them together, and each goes its own way. So their **disagreement** is a measure of what they don't know. This is a **deep ensemble**, and after many cleverer ideas it's still among the best ([Lakshminarayanan and others, 2016](https://arxiv.org/abs/1612.01474)).

```python
import numpy as np, warnings
from sklearn.neural_network import MLPRegressor
warnings.filterwarnings("ignore")
rng = np.random.default_rng(0)
truth = lambda x: np.sin(3 * x)
x = np.concatenate([rng.uniform(-2, -0.5, 120), rng.uniform(1.0, 2.0, 80)])      # a gap in the middle, nothing beyond ±2
y = truth(x) + rng.normal(0, 0.1, 200)
nets = [MLPRegressor(hidden_layer_sizes=(50, 50), activation="tanh", solver="lbfgs", alpha=0.01, max_iter=3000, random_state=s).fit(x[:, None], y) for s in range(5)]

print("     x   truth   average   disagreement")
for v, where in ((-1.2, "data"), (1.5, "data"), (0.3, "in the gap"), (3.0, "far outside")):
    p = np.array([n.predict([[v]])[0] for n in nets])
    print(f"{v:6} {truth(v):7.2f} {p.mean():9.2f} {p.std():14.2f}   {where}")
```

```output
     x   truth   average   disagreement
  -1.2    0.44      0.43           0.00   data
   1.5   -0.98     -0.98           0.00   data
   0.3    0.78     -0.23           0.12   in the gap
   3.0    0.41      1.65           0.24   far outside
```

Small where there's data, and much larger in the gap and outside. Note too that the average can be far off there. The disagreement warns you of it.

## Cheaper ways

Five networks cost five times as much. Alternatives:

| Method | How | Price |
| --- | --- | --- |
| **Dropout left on** | run one network 20 times with random units off, and look at the spread | 20 runs, one training |
| **Snapshots** | save the network at several points of one training run | one training, several runs |
| **Only the last layer** | treat just the final weights as uncertain, which can be computed exactly | almost nothing |
| **Ensembles** | five trainings | five of everything |

They're usually worse than five real networks, in about this order from worse to better. It depends on the task, so measure.

## The noise in the data as well

Disagreement covers only what the **networks** don't know. Even in the best-known region, single houses vary. So let the network give two numbers: its guess, and how much cases scatter around it. Train it with the probability of the true value under a [[Continuous Distributions|normal distribution]] with that mean and that spread. Where it can't do better, it learns to admit a large spread.

Add up the two kinds of variance, and you have the error bar.

## Is the bar honest?

Don't believe it. Count. Of all cases with a "90% range", do about 90% lie within? Ask this separately for the cases with narrow and with wide bars. If only 75% do, the bars are too short, which is the usual fault. A simple cure is to stretch all of them by a factor found on held-out data. [[Conformal Prediction]] does that with a guarantee.

## What to do with it

An error bar that nobody uses is decoration. Decide beforehand:

* Above this width, a **person** decides.
* The widest cases are **labelled next** ([[Active Learning]]).
* A wide bar means that we **plan** for the bad case.

## Where it lets you down

* **They can all be wrong together.** The networks share their data and their design. If a feature misled one, it misled all of them.
* **Far outside** they sometimes agree on nonsense. So check separately whether an input is unlike anything known ([[Spotting Unfamiliar Inputs]]).
* **A changed world.** Yesterday's error bars don't fit tomorrow's data.

## Practise

<details><summary>Five networks disagree strongly about one customer. What does that say, and what doesn't it say?</summary>
There were few similar customers in the training data. It doesn't say which of the five is right.
</details>

<details><summary>The networks agree everywhere, and the errors are still large. What kind of uncertainty is this?</summary>
Noise in the data. The networks know all there is to know from these features.
</details>

## Key terms

* **Deep ensemble:** several networks trained from different starts, whose spread shows what they don't know.
* **Monte Carlo dropout:** leaving dropout on in use, and repeating the prediction.
* **Coverage:** how often the truth really lies in the stated range.
