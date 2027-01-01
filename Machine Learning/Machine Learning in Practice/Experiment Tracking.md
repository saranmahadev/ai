You trained forty models this month. Which one scored 0.91, with what settings, on which data? If the answer is "I think it was the Tuesday one", you do not have a result. **Experiment tracking** writes down, for every run, what went in and what came out.

**You need:** [[The ML Workflow]] and [[Version Control with Git]].

## What to write down

* the **settings** (learning rate, features used, seed);
* the **code version**, as a Git commit;
* the **data version**, for example a fingerprint of the file;
* the **results**, on training and validation data;
* **when**, how long it took, and one line on **why you ran it**.

People leave out the data version and the reason, and those are the two they miss later.

## A tracker in fifteen lines

```python
import hashlib, json, pathlib, tempfile
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

LOG = pathlib.Path(tempfile.mkdtemp()) / "runs.jsonl"                    # one line per run, never rewritten

def fingerprint(array):
    return hashlib.sha256(np.ascontiguousarray(array).tobytes()).hexdigest()[:8]

def track(why, model, settings, data):
    a, b, ya, yb = data
    model.fit(a, ya)
    run = {"why": why, "settings": settings, "data": fingerprint(a),
           "train": round(model.score(a, ya), 3), "validation": round(model.score(b, yb), 3)}
    with LOG.open("a") as f:
        f.write(json.dumps(run) + "\n")

X, y = load_breast_cancer(return_X_y=True)
data = train_test_split(X, y, test_size=0.3, random_state=0)
track("baseline", make_pipeline(StandardScaler(), LogisticRegression()), {"model": "linear"}, data)
for k in (1, 5, 25):
    track("is it a local pattern?", make_pipeline(StandardScaler(), KNeighborsClassifier(k)), {"model": "knn", "k": k}, data)
other = train_test_split(X, y, test_size=0.3, random_state=7)
track("same as baseline, by a colleague", make_pipeline(StandardScaler(), LogisticRegression()), {"model": "linear"}, other)

for line in LOG.read_text().splitlines():
    r = json.loads(line)
    print(f"{r['validation']:.3f}  train {r['train']:.3f}  data {r['data']}  {r['settings']}  {r['why']}")
```

```output
0.977  train 0.990  data ef5b69b5  {'model': 'linear'}  baseline
0.936  train 1.000  data ef5b69b5  {'model': 'knn', 'k': 1}  is it a local pattern?
0.959  train 0.972  data ef5b69b5  {'model': 'knn', 'k': 5}  is it a local pattern?
0.947  train 0.957  data ef5b69b5  {'model': 'knn', 'k': 25}  is it a local pattern?
0.971  train 0.990  data e4920b48  {'model': 'linear'}  same as baseline, by a colleague
```

Look at the first and last lines. Same model, same settings, and another score. Without the fingerprint you would be hunting for a bug. With it you see at once that the **data** differed: a colleague split it another way.

The training score earns its place too. The `k = 1` run is perfect on training data and not on validation: it has memorised.

## When to use a real tool

A file like this is enough for one person. When several people run experiments, or you want curves over time and plots to compare, use a tool: [MLflow](https://mlflow.org) is open source and can run on your own machine, and there are hosted services with more comfort. They all record the same things as above. What they add is a page to search and compare, and a place to store the trained models.

Before sending anything to a hosted service, check what goes along with it. Sample rows and file names can contain things that should not leave the building.

## The number you must not trust

Forty runs, and you pick the best validation score. That score is now **too good**. Some of it is luck, and by choosing the highest you chose the luckiest ([[Hyperparameter Tuning]]).

The log helps here as well, since it tells you **how many** you tried. Report that with the result, and measure the chosen one once on test data that no run has seen.

## Write down the failures

The runs that did not work are the ones you will repeat in six months if there is no note of them. "Tried removing the date features: 2 points worse" is a result.

## Practise

<details><summary>Two runs have equal settings and equal data and differ by 0.4 points. What might be missing from the log?</summary>
The random seed, the code version or the library versions. Any of them can change a result.
</details>

<details><summary>Why write a new line for each run and never edit old ones?</summary>
The log is evidence. If results can be changed later, by mistake or by hope, it proves nothing.
</details>

## Key terms

* **Run:** one training with its settings, data, code version and results.
* **Data fingerprint:** a short code that changes if the data changes.
