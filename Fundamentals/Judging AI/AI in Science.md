For fifty years, finding the shape of one protein could take a doctoral student years in a laboratory. Today a computer predicts it in minutes, and shapes for some 200 million are free to download. This is AI's clearest success in science. It is worth asking why it worked there, since it doesn't work everywhere.

**You need:** [[Types of Tasks]] and [[Generalization]].

*Last reviewed January 2027.*

## Three cases

**Shapes of proteins.** A protein is a chain that folds into a shape, and the shape decides what it does. AlphaFold learned to predict the shape from the chain ([Jumper and others, 2021](https://doi.org/10.1038/s41586-021-03819-2)). It won a competition in which the true shapes were known to the judges, and to no one else. Part of the 2024 Nobel Prize in Chemistry went to this work.

**The weather.** GraphCast learned from some forty years of past weather, and forecasts ten days ahead in under a minute ([Lam and others, 2023](https://doi.org/10.1126/science.adi2336)). On most of the quantities tested it did better than a leading system that computes the physics on a supercomputer.

**New antibiotics.** A model was trained on about 2,300 substances that had been tested for killing bacteria. Then it ranked thousands more. One of its picks, halicin, worked in mice against bacteria that resist other drugs ([Stokes and others, 2020](https://doi.org/10.1016/j.cell.2020.01.021)).

## What they have in common

| | Proteins | Weather | Antibiotics |
| --- | --- | --- | --- |
| Many examples of good quality | about 170,000 measured shapes | decades of records | 2,300 tests |
| A clear question | chain → shape | today → in ten days | substance → kills or not |
| An answer that can be **checked** | measure the shape | wait ten days | try it in the lab |

The last row matters most. In science a prediction isn't a result. It is a **suggestion of what to test**.

## Why ranking is enough

A model need not be right often. It needs only to put the good candidates near the top. Suppose 1 substance in 1,000 works, and the laboratory can test 200:

```python
import numpy as np
rng = np.random.default_rng(0)
n, works = 100_000, 100
def found(strength, tests=200, rounds=200):
    hits = []
    for _ in range(rounds):
        score = rng.normal(size=n)
        score[:works] += strength                # the working ones score higher on average
        top = np.argpartition(-score, tests)[:tests]
        hits.append((top < works).sum())
    return np.mean(hits)

for name, s in (("choosing at random", 0), ("a weak model", 1), ("a decent model", 2), ("a strong model", 3)):
    print(f"{name:20} {found(s):5.1f} working substances among 200 tests")
```

```output
choosing at random     0.2 working substances among 200 tests
a weak model           3.0 working substances among 200 tests
a decent model        18.3 working substances among 200 tests
a strong model        52.0 working substances among 200 tests
```

Even the decent model is wrong about more than nine of ten of its picks. And it finds some ninety times as much as chance. That is how a tool which is mostly wrong can change a field, **provided something checks it**.

## Where it goes wrong

* **Testing on near copies.** If the test contains close relatives of the training data, the score is fine and the model fails on anything new. Many published results suffer from this ([[Generalization]]).
* **Predicting without understanding.** A forecast that is right says nothing about **why**. For what happens if we change something, you need causes.
* **Outside its experience.** A model of past weather has seen few record heatwaves, and the climate is changing.
* **Claims ahead of checks.** Lists of thousands of "new materials" are candidates. Someone must still make them, and some turn out to be known or impossible to make.
* **Language models as authors.** They can search and summarise, and they also invent references. In science, an unchecked sentence is worth nothing.

## What changes for scientists

The bottleneck moves. Once ideas and predictions are cheap, the scarce things are good **questions**, good **measurements** and **time in the laboratory**. The fields that gained most were those that had collected clean, open data for decades before anyone thought of AI. The protein shapes had been gathered by thousands of researchers since 1971.

## Practise

<details><summary>A model predicts earthquakes perfectly on past data. What do you ask first?</summary>
How the test was split. If quakes from the same series were in both parts, it may have recognised them. Ask for forecasts made before the event.
</details>

<details><summary>Why did AI help with protein shapes long before it helped with, say, curing dementia?</summary>
For shapes there were many clean examples, a precise question and a quick way of checking. For dementia all three are missing.
</details>

## Key terms

* **Hit rate:** the share of tested candidates that work.
* **Blind test:** checking predictions against answers that the predictors could not have seen.
