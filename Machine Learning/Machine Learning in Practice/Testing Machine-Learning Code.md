With ordinary code you know the right answer and can check it. With a model you do not; that is why you are training one. So how do you test it? By checking things that must be true **whatever** it learned.

**You need:** [[Testing Your Code]] and [[Pipelines and Leakage]].

## Four kinds of test

**1. Can it learn at all?** Give it ten examples and train until it knows them by heart. If it cannot reach nearly zero error on ten, something is broken: the labels are shuffled, the gradient is wrong, or the loss is fed the wrong thing. It takes seconds, and it is the best test there is.

**2. Does it beat a fool?** Compare with always giving the commonest answer. A model below that has a bug, not a weakness.

**3. Does it stay put when it should?** Some changes should not alter the answer. "I need a loan, I am Ravi" and "…I am Maria" should be treated alike. Adding a space should not turn spam into not-spam.

**4. Does it move the right way?** Some changes should push the answer in a **known direction**. A larger flat of the same kind should not get a lower price.

The last two are borrowed from [CheckList](https://arxiv.org/abs/2005.04118) (2020), which used them to find many faults in language systems that had excellent scores.

## Find the fault that the score hides

Here a model predicts house prices. By mistake, the data contains a batch in which the area was entered in square **feet** and not metres.

```python
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
r = np.random.default_rng(0)

def houses(n):
    area, rooms, age = r.uniform(40, 200, n), r.integers(1, 6, n), r.uniform(0, 60, n)
    price = 2.0 * area + 10 * rooms - 1.0 * age + r.normal(0, 10, n)
    return np.c_[area, rooms, age], price

X, y = houses(2000)
spoiled = X.copy()
spoiled[:400, 0] *= 10.76                                     # square feet
test_X, test_y = houses(1000)

def learns_by_heart(model):
    few = model().fit(X[:10], y[:10])
    return few.score(X[:10], y[:10]) > 0.99

def beats_a_fool(fitted):
    return np.abs(fitted.predict(test_X) - test_y).mean() < 0.5 * np.abs(test_y.mean() - test_y).mean()

def larger_never_cheaper(fitted):
    base = np.array([[100.0, 3, 20]])
    prices = [fitted.predict(base + [[extra, 0, 0]])[0] for extra in (0, 25, 50, 90, 400)]     # up to 500 square metres
    return prices, all(b > a - 15 for a, b in zip(prices, prices[1:]))

make = lambda: GradientBoostingRegressor(n_estimators=200, random_state=0)
print("learns ten by heart:", learns_by_heart(make))
for name, data in (("clean data", X), ("spoiled data", spoiled)):
    m = make().fit(data, y)
    prices, ok = larger_never_cheaper(m)
    print(f"{name:12}  score {m.score(test_X, test_y):.3f}   beats a fool: {beats_a_fool(m)}   larger never cheaper: {ok}  {np.round(prices).astype(int).tolist()}")
```

```output
learns ten by heart: True
clean data    score 0.987   beats a fool: True   larger never cheaper: True  [214, 257, 309, 388, 414]
spoiled data  score 0.987   beats a fool: True   larger never cheaper: False  [212, 259, 310, 385, 103]
```

The ordinary score does not notice at all. The direction test fails at once: the spoiled model thinks a house of 500 square metres is worth less than one of 190, because it has "seen" many at around 500 that were really 46.

You did not need to know the right price. You only had to know that a bigger house is not cheaper.

## Test the data as well

Most faults come in through the data, so check it each time it arrives, before training:

* the columns are all there, with the right types;
* values lie in a sensible range (an area of 2,000 square metres deserves a question);
* the share of missing values has not jumped;
* no example is in both training and test data.

The second line would have caught the square feet before any model was trained.

## When to run what

| When | Test |
| --- | --- |
| at every code change | learns ten by heart; unit tests of the data steps |
| at every new batch of data | columns, ranges, missing values |
| before a new model goes live | directions, stays put, groups one by one, better than the **current** model |

Keep a list of real cases the model got wrong in the past. Every new version must get them right, or someone must say why not.

## Practise

<details><summary>What direction test could you write for a model that predicts ice cream sales?</summary>
With everything else equal, a warmer day should not predict clearly lower sales.
</details>

<details><summary>The model cannot learn ten examples by heart. Name two likely causes.</summary>
Inputs and labels do not belong together; or a bug in the loss or the updates, or a learning rate so small that nothing moves.
</details>

## Key terms

* **Invariance test:** a change that should not alter the answer.
* **Directional test:** a change that should push the answer a known way.
