The dangerous mistakes in data work do not stop the program. It runs to the end and gives a number that is a little wrong. **Tests** are small checks, written once and run always, that catch such mistakes while you still remember what you did.

**You need:** [[Writing Functions]] and [[Reading an Error Message]].

## A function that looks right

Split some data into a part for training and a part for testing. Spot the mistake:

```python
import numpy as np

def split(X, y, share=0.8, seed=0):
    r = np.random.default_rng(seed)
    cut = int(len(X) * share)
    return X[r.permutation(len(X))[:cut]], y[r.permutation(len(X))[:cut]]

X = np.arange(10).reshape(-1, 1)
y = X[:, 0] * 100                            # the answer for 3 is 300, and so on
train_X, train_y = split(X, y)
print("shapes:", train_X.shape, train_y.shape)
print("first rows:", train_X[:4, 0], train_y[:4])
```

```output
shapes: (8, 1) (8,)
first rows: [4 6 2 7] [200 900 300 600]
```

The shapes are perfect. But `X` and `y` were shuffled **separately**, so the questions no longer belong to the answers. A model trained on this learns nothing. You would spend a week trying better models.

## Write down what must be true

A test states something that has to hold:

```python
def test_rows_stay_together():
    train_X, train_y = split(X, y)
    assert np.array_equal(train_X[:, 0] * 100, train_y), "X and y were shuffled differently"

def check(test):
    try:
        test(); print("ok     ", test.__name__)
    except AssertionError as error:
        print("FAILED ", test.__name__, "-", error)

check(test_rows_stay_together)

def split(X, y, share=0.8, seed=0):                         # repaired: one order for both
    order = np.random.default_rng(seed).permutation(len(X))[:int(len(X) * share)]
    return X[order], y[order]

check(test_rows_stay_together)
```

```output
FAILED  test_rows_stay_together - X and y were shuffled differently
ok      test_rows_stay_together
```

In a real project, put tests in files named `test_….py`, install **pytest**, and type `pytest`. It finds and runs every function whose name starts with `test_`, and shows the values when one fails. You do not need the `check` function above.

## What is worth testing

You cannot test everything, and need not. These four kinds find most mistakes:

* **A case you can do by hand.** Three rows, answer worked out on paper.
* **Something that must always hold.** After scaling, the average is 0. Probabilities add to 1. No row is in both training and test data.
* **The edges.** An empty list, a single row, a missing value, all values equal.
* **Every bug you have met.** Write the test that shows it, *then* repair it. It will never come back unnoticed.

```python
def rescale(v):
    v = np.asarray(v, float)
    spread = v.max() - v.min()
    return (v - v.min()) / spread if spread > 0 else np.zeros_like(v)

def test_by_hand():        assert np.allclose(rescale([150, 160, 200]), [0, 0.2, 1])
def test_always_in_range():
    for seed in range(100):
        out = rescale(np.random.default_rng(seed).normal(size=20))
        assert out.min() == 0 and abs(out.max() - 1) < 1e-12
def test_all_equal():      assert np.array_equal(rescale([5, 5, 5]), [0, 0, 0])

for t in (test_by_hand, test_always_in_range, test_all_equal):
    check(t)
```

```output
ok      test_by_hand
ok      test_always_in_range
ok      test_all_equal
```

## Comparing fractions

`0.1 + 0.2 == 0.3` is **False** on a computer, because fractions are stored with tiny errors. Never compare them with `==`. Use `np.allclose(a, b)`, as above, or `pytest.approx`.

## Tests with chance in them

If a function draws random numbers, fix the seed, so that the test gives the same result each time. A test that fails one day in twenty teaches everyone to ignore it, and is worse than none.

## When a test is not worth it

Do not test that NumPy can add. Do not test the exact wording of a message, or you will be repairing tests all day. And while you explore in a notebook, leave it: you do not yet know what should be true. Write tests when a piece of code starts to be **relied upon**.

Testing a *model*, where the right answer is not known in advance, needs other ideas. [[Machine Learning]] comes to them.

## Practise

<details><summary>What would you test in a function that removes duplicate customers?</summary>
A small case by hand; that running it twice changes nothing more; that an empty table works; and that no customer disappears altogether.
</details>

<details><summary>A test passes the first time you run it. Why break the code on purpose?</summary>
To see the test fail. One that cannot fail checks nothing, and it is easy to write one by accident.
</details>

## Key terms

* **Unit test:** a small automatic check of one piece of code.
* **Regression test:** a test that stops a repaired bug from returning.
